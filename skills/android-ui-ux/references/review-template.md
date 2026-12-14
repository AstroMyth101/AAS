# Android UI/UX review template

Use only relevant sections. Replace placeholders with observed evidence; remove unused rows.

## Scope and task

- App/build and existing UI stack:
- Task, entry point, and observable successful outcome:
- Expected saved/unsaved behavior:
- Evidence available: mockup, source, running build, accessibility tree, recordings, measurements:
- Tested conditions: Android/target SDK, window dimensions, locale, theme, font/display scale, input methods:
- Capability or environment limits:

## Journey and baseline

| Journey | Completion criterion | Baseline evidence | Result after change |
| --- | --- | --- | --- |
| Common task | Concrete final state | Measured or unmeasured | Status and evidence |
| Invalid entry and correction | Original input remains editable; corrected value succeeds | Observed behavior | Observed behavior |
| Interrupted task | Documented draft/state recovery | Observed behavior | Observed behavior |

Record timing method, number of trials, actions, errors, and conditions before claiming an improvement. Do not present estimated time savings as measured results.

## Prioritized findings

| Priority | Finding and affected task | Evidence and conditions | Proposed or implemented change | Acceptance check |
| --- | --- | --- | --- | --- |
| Blocks completion / major friction / minor issue | Specific defect | Observation, code inference, or hypothesis | Smallest useful change | Reproducible expected result |

Distinguish usability defects from aesthetic preferences. Attach source links to version-sensitive platform claims.

## Verification

| Area | Exact scenario | Result | Evidence or limitation |
| --- | --- | --- | --- |
| Entry and IME | Edit, paste, select, compose, submit, correct | Status | |
| State and recovery | Empty, loading, offline, error, retry | Status | |
| Layout | Narrow/wide, transition boundary, height constraint | Status | |
| Accessibility | TalkBack journey, focus, Switch Access/keyboard, contrast | Status | |
| Presentation | Font/display scale, light/dark, real RTL text | Status | |
| Navigation | Back, cancellation, modal dismissal, restored context | Status | |

## Delivery

Explain what changed, why it improves the task, what was actually verified, and which risk remains. Do not use a polished screenshot, successful build, or clean scanner result as a general accessibility certification.

Use PASS, FAIL, PARTIAL, BLOCKED, NOT_RUN, or NOT_APPLICABLE with the definitions in SKILL.md; keep unmet required checks visible.
