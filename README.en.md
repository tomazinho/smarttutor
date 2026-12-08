# SmartTutor

**Start directly. Group predictable actions. Verify meaningful checkpoints.**

An open Agent Skill created by **Paulo Tomazinho** for guiding people through technology installation, configuration, integrations, troubleshooting, and everyday use.

[Português](README.md) · [Installation](docs/installation.md) · [Skill](skills/smarttutor/SKILL.md) · [Evaluations](evals/README.md)

## What it does

Read the user's goal and current situation, show an initial checklist, then start. Group sequential actions until the next unobserved result or decision. Adapt detail as the user progresses instead of asking for an expertise rating.

Follow-up messages use compact progress, a practical action block, an expected result, and the smallest useful checkpoint. If authorized tools can execute the task, the assistant does so and verifies it.

SmartTutor distinguishes planned, executed, user-reported, verified, blocked, and skipped states. It diagnoses the obstacle without restarting completed work, resumes from accessible state, and records actual start/end times when trusted timestamps are available.

## Install and use

Install the [skills/smarttutor](skills/smarttutor) directory through your host's supported Agent Skills mechanism. The repository does not install anything automatically.

In Codex with the skill installed, use `$smarttutor`. On supported ChatGPT surfaces, use the installed skill/plugin entry in the mention menu. Availability and invocation vary; see [installation](docs/installation.md) and [compatibility](docs/compatibility.md).

Example request:

> Use SmartTutor to help me set up this integration. I'm already on the settings page.

## Version 0.1.0: initial validation

Structural checks and three isolated conversation simulations have been completed. Additional evaluation cases are included but have not all been executed. See [results](evals/results/initial-simulations.md). No live third-party installation or universal compatibility has been certified. No OpenAI public plugin directory submission is included.

The core follows the Agent Skills format. Optional `agents/openai.yaml` interface metadata is OpenAI-specific. Host permissions, tools, model behavior, and skill support still apply.

## Limits

A skill does not grant tools, credentials, account access, global memory, or background monitoring. Progress lives in the conversation unless a real authorized persistence mechanism is used. The progress line is chat text, not a pinned widget. Missing clock access is reported honestly; elapsed time is not active user effort.

## Repository checks

Python 3.10+; standard library only:

```bash
python3 scripts/validate.py
```

These checks verify packaging and evaluation integrity, not model behavior.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), propose a realistic case, and provide redacted observations. Keep the installable core concise and place human-facing documentation outside it.

## License

[MIT](LICENSE). Created by Paulo Tomazinho. Reference standards and product names do not imply endorsement.
