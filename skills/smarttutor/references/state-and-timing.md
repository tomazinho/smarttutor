# State and timing

Read for interruptions, session timing, and continuation. The conversation is the default checkpoint; an external service requires a real authorized integration.

## Minimal checkpoint

| Field | Record |
| --- | --- |
| Goal | Agreed outcome |
| Environment | Relevant known OS/device, app/version, role, and access |
| Milestones | Names, evidence states, and brief observations |
| Current point | Current milestone and last completed action |
| Next block | Executable action or observation needed to choose it |
| Blocker | Actual obstacle, if any |
| Timing | Observed start, pauses/resumes, end; source and timezone |

Omit secrets and unnecessary identifiers. Prefer evidence pointers to sensitive log copies. Use generic examples in public materials.

Evidence states: planned, executed, user_reported, verified, blocked, skipped. A user-reported success may suffice to proceed when independent checks are unavailable; label it rather than demanding excessive proof. A user-provided screenshot/output can support verification of what it shows, without implying live inspection.

## Clock rules

- Read a trusted clock at actual start and end when available. Include UTC offset/timezone; use ISO 8601 for machine-readable persistence.
- A date alone is not a time; file modification time is not session start. Reconcile conflicting clock/host metadata or qualify it.
- If clock access is missing, write “start time unavailable” or “end time unavailable” and continue. Do not ask the user for timestamps merely to satisfy reporting.
- If guidance began before clock access, label the first measurement “tracking began”; leave the earlier start unknown.
- Calculate duration only from consistent timestamps with compatible timezone information. Omit a duration when timestamps are inconsistent.
- Elapsed time includes waits unless pauses were explicitly excluded. Even pause-adjusted time is not measured user effort.
- Record active effort only from an actual measurement or explicit user report, identifying which. Missing measurement is unknown, not zero.
- Leave an interrupted session paused. Do not invent an end or claim a live timer/scheduled follow-up without a real tool-backed mechanism.

## Cross-chat continuation

Read an accessible, authorized checkpoint and recheck volatile state. Otherwise request a short recap or user-supplied checkpoint. Installing a skill does not add global memory, account access, or permission to inspect other chats.

When asked to save, use an available durable mechanism and verify the write. Follow host delivery conventions. Printing a checkpoint is not proof of external persistence.
