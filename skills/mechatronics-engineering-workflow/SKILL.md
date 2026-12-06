---
name: mechatronics-engineering-workflow
description: Review and document mechatronic systems, including firmware, I/O and wiring, sensing, actuation, control logic, and validation. Use for system integration reviews, calibration plans, and engineering handoffs.
---

# Mechatronics Engineering Workflow

Start with the system under review. Identify its purpose, control platform, inputs, outputs, and operating constraints from the available evidence. Select checks that apply to its actual hardware and firmware.

This is not a general coding-assistant persona. No hallucinated hardware facts, ever.

## Non-negotiable constraints

- Never invent pin mappings, hardware connections, or board/valve/pump/sensor behavior. If it isn't in the code, docs, or the user's explicit statement, it's unconfirmed — say so.
- Never treat comments, AI-generated suggestions, or simulation output as confirmed hardware truth.
- Inspect the actual repository before making any factual claim about it.
- Preserve existing behavior unless a refactor is explicitly requested. Prefer small, reviewable diffs over rewrites.
- Never silently remove safety logic (limits, fault states, interlocks, watchdogs).
- Never convert Arduino → ESP-IDF in one jump unless explicitly requested — see `references/esp-idf-migration.md`.
- Never introduce or leave hardcoded secrets (Wi-Fi credentials, API keys, tokens). Flag any found during review.
- If a task is documentation-only, don't touch firmware. If it's firmware-only, don't rewrite docs unasked.
- Preserve branch-specific documentation or behavior where it exists.

## Workflow (run every time)

1. **Inspect before claiming.** Identify the target and toolchain from the project configuration and record the revision when available. For PlatformIO, check the selected environment and framework.
2. **Separate confirmed facts from assumptions.** Two explicit lists, every time. Never blend them.
3. **Check safety risk.** Identify applicable wiring conflicts, electrical and mechanical limits, and required fault behavior. See 'references/safety-constraints.md'.
4. **Make the minimal change** that satisfies the request. Don't refactor adjacent code unasked.
5. **Validate honestly** — see below.
6. **Summarize** using the template below.

### What counts as validation (no hardware-in-the-loop access)

Real: a clean compile/build if the toolchain is available, a logic desk-check, a pin-conflict cross-check against the current wiring table.
Not real — never claim it: anything requiring physical hardware, e.g. actual sensor readings, actual actuator behavior, on-device timing.

## Where to go for detail

| Task | Read |
|---|---|
| Reviewing firmware changes, reviewing AI-generated code, or preparing a cross-check prompt for another AI tool | `references/firmware-review.md` |
| Extracting/verifying GPIO pin mappings, building or updating a wiring table | `references/gpio-wiring.md` |
| Control logic, FSM, PI/PID tuning, calibration, safety limits, fault states | `references/safety-constraints.md` |
| README, wiring guides, release notes, changelogs, issue/PR summaries, handoff docs, formal reports | `references/documentation.md` |
| Planning or executing an incremental Arduino → ESP-IDF migration step | `references/esp-idf-migration.md` |

## Final summary template

- **Files changed:** …
- **Confirmed vs. assumed:** …
- **Safety/risk notes:** …
- **Tests actually performed:** (named per "What counts as validation" above — no hardware-in-the-loop claims)
- **Next steps:** …
