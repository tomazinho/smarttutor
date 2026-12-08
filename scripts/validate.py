#!/usr/bin/env python3
"""Validate SmartTutor packaging and evaluation integrity; no model evaluation."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "smarttutor"
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

required = [
    "README.md", "README.en.md", "LICENSE", "CONTRIBUTING.md",
    "AGENTS.md", "CHANGELOG.md", "docs/installation.md",
    "docs/compatibility.md", "docs/design.md", "docs/examples.md",
    "skills/smarttutor/SKILL.md", "skills/smarttutor/agents/openai.yaml",
    "skills/smarttutor/references/state-and-timing.md",
    "skills/smarttutor/references/interaction-examples.md",
    "evals/scenarios.json", "evals/results/initial-simulations.md",
]
for name in required:
    require((ROOT / name).is_file(), f"Missing file: {name}")

if (SKILL / "SKILL.md").is_file():
    text = (SKILL / "SKILL.md").read_text()
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    require(bool(match), "SKILL.md frontmatter missing")
    if match:
        fields = {}
        for line in match.group(1).splitlines():
            key, separator, value = line.partition(":")
            require(bool(separator), "Invalid frontmatter line")
            fields[key] = value.strip()
        require(set(fields) == {"name", "description"}, "Unexpected/missing core fields")
        require(fields.get("name") == "smarttutor", "Skill name mismatch")
        require(1 <= len(fields.get("description", "")) <= 1024, "Description length invalid")
    require(len(text.splitlines()) < 500, "Core should remain under 500 lines")
    require("TODO" not in text and "[INSERT" not in text, "Unfinished core placeholder")
    ui = (SKILL / "agents/openai.yaml").read_text() if (SKILL / "agents/openai.yaml").exists() else ""
    require("$smarttutor" in ui, "Default UI prompt must invoke $smarttutor")
    for name in ["README.md", "CHANGELOG.md", "INSTALLATION_GUIDE.md"]:
        require(not (SKILL / name).exists(), f"Human docs inside installable core: {name}")

markdown_files = list(ROOT.rglob("*.md"))
for path in markdown_files:
    if ".git" in path.parts:
        continue
    text = path.read_text()
    require("/home/agent/" not in text and "/workspace/scratch/" not in text,
            f"Internal development path in {path.relative_to(ROOT)}")
    for target in re.findall(r"!?(?:\[[^\]]*\])\(([^)]+)\)", text):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0].strip("<>")
        if target:
            require((path.parent / target).exists(),
                    f"Broken local link in {path.relative_to(ROOT)}: {target}")

scenario_file = ROOT / "evals/scenarios.json"
if scenario_file.exists():
    try:
        data = json.loads(scenario_file.read_text())
        require(data["skill_name"] == "smarttutor", "Evaluation skill mismatch")
        require(data["version"] == "0.1.0", "Unexpected evaluation version")
        cases = data["scenarios"]
        ids = [case["id"] for case in cases]
        require(len(ids) == len(set(ids)), "Duplicate scenario IDs")
        require(len(cases) >= 12, "Evaluation coverage unexpectedly reduced")
        executed = set()
        for case in cases:
            require(case["mode"] == "simulation", f"Unreviewed live scenario {case['id']}")
            require(bool(case["input"]) and bool(case["context"]), f"Missing input {case['id']}")
            require(bool(case["rubric"]), f"Missing rubric {case['id']}")
            require(case["status"] in {"executed_initial", "not_run"},
                    f"Unknown execution status {case['id']}")
            if case["status"] == "executed_initial":
                executed.add(case["id"])
        require(executed == {"ST-01", "ST-02", "ST-03"}, "Executed-case record mismatch")
    except (ValueError, KeyError, TypeError) as exc:
        errors.append(f"Invalid scenario data: {exc}")

require("MIT License" in (ROOT / "LICENSE").read_text() if (ROOT / "LICENSE").exists() else False,
        "MIT license missing")
if errors:
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    sys.exit(1)
print("PASS: core format, local references, interface, license, public paths, and 12 scenarios.")
print("Behavioral evidence: 3 isolated simulations recorded; 9 cases not yet run.")
