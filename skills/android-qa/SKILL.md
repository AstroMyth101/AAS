---
name: android-qa
description: Plan and perform evidence-based Android QA for installed user workflows, regressions, imports and exports, migrations, diagnostics, accessibility, performance, and release acceptance. Use when testing an APK, interpreting host versus device results, collecting beta feedback, or deciding whether an Android requirement is verified.
---

# Android QA

## Establish the test contract

1. Identify the user outcome, changed behavior, risk, acceptance criteria, available devices, and time/resource budget. Reuse valid evidence; extend tests only to resolve a concrete risk or required gate.
2. Inspect the actual app stack, build variants, existing tests, available automation, and supported OS range. Use the project's compatible framework versions. Do not migrate stacks or install a new framework just to run a familiar test.
3. Record source revision, artifact SHA-256, application ID, version name/code, variant, signing-certificate digest, and relevant build settings. Distinguish candidate, test companion, and accepted installation.
4. Record each environment's source: host JVM, Android emulator, locally attached physical device, remotely hosted physical device, or owner report. Record exact model, Android/API, One UI when applicable, ABI, memory page size, window, locale, and relevant settings; write `unknown` for missing values.
5. Bind device commands to an explicitly selected authorized device. Avoid global ADB cleanup, resets, or actions that could affect unrelated sessions. Never replace, clear, or uninstall an accepted installation without task authority and a recovery plan.
6. Use synthetic fixtures and minimize logs. Keep account identifiers, device serials, credentials, private records, screenshots, and connection endpoints out of public evidence.

## Choose evidence that can establish the requirement

| Requirement | Useful evidence | Insufficient on its own |
| --- | --- | --- |
| Calculations or parser rules | Targeted unit/property tests with expected values | UI launch |
| Android storage/provider behavior | Instrumented tests and the installed picker flow | JVM fakes or an empty permissions screen |
| Critical user journey | Installed artifact, visible actions, resulting durable state | Calling an internal method or test-only endpoint |
| Encryption or signing continuity | Relevant security checks and approved baseline comparison | Self-reported diagnostics or malware-scan result |
| Device compatibility | Exact artifact on the required OS/hardware configuration | Emulator skin, another model, or brand name |
| Accessibility | Semantics, focus, assistive input and visual checks | Screenshots alone |
| Performance | Repeatable measured workload and device/build conditions | Streamed video smoothness or a debug-only run |

Choose the lowest-cost test that can answer the question, then add installed workflows for platform boundaries and critical journeys. Load `android-security` for security evidence, `android-compatibility` for configuration coverage, or the relevant Android/Samsung UI skill for interaction review only when needed. Use existing emulator/performance skills or tooling when available; do not claim that their installation provides hardware access. This skill supplies QA procedure, not an orchestration launch or model assignment.

## Execute in a bounded order

1. **Artifact and install:** Check hashes, manifest, intended signing relationship, clean install, and upgrade as separately scoped cases. Inspect install errors before changing device policy. Stop on an unexpected signer or data-loss risk.
2. **Smoke:** Launch, navigate, identify build, enter a synthetic record, reopen and verify persisted results. Count these observations separately from comprehensive qualification.
3. **Installed workflows:** Start at the visible entry point, perform the action as a user, and verify end state after reopen. Exercise create/edit/delete/undo, validation, duplicates, empty states, long lists, search, and applicable offline behavior.
4. **Platform boundaries:** Test imports/exports through the system picker and actual providers; cancellation, inaccessible URI, lost grant, malformed content, large input, failed write and retry. Compare round-trip records and totals using an independent expected fixture. Do not equate a visible file with a valid backup.
5. **Lifecycle and recovery:** Separate rotation/recreation from process death, force-stop, reboot, and OS background restriction. Test the relevant transition with documented preconditions and confirm no duplicate or lost committed action. Never silently treat one mechanism as all of them.
6. **Migration and updates:** Start with a known previous schema and approved signer. Check data as well as schema, interruption, rollback or recovery behavior, and retry. A renamed test package or alternate signer is useful scoped evidence, not proof of the real upgrade path.
7. **UI and accessibility:** Check phone/tablet windows, split-screen, navigation/keyboard insets, light/dark themes, increased font/display size, RTL, TalkBack, focus order, and supported keyboard/pointer input. Read [scenario selection](references/scenarios-and-sources.md) for the targeted cases.
8. **Security and diagnostics:** Verify declared screenshot behavior on a documented fresh state and toggle state; restore test changes. Inspect diagnostics for data leakage and useful stable error codes. A screenshot without the setting/preconditions proves only that capture occurred in that state.
9. **Responsiveness:** Measure the changed startup, scrolling, save, or import path with a representative fixture. Record release/debug differences, repetitions, warm/cold conditions, thermal/network influences, and raw trace links. Do not invent a performance target after seeing the result.

Check intended notification behavior before filing a permissions defect; notification permission, channels, OS settings and background execution are separate conditions. An unused or disabled notification capability need not be a bug.

Prefer stable semantic selectors and condition-based waits with timeouts to blind coordinates or long sleeps. Record the first failure, environment, and reproduction before retries. Report retries and flaky results; do not convert a failing first run into an unqualified pass. If a requirement cannot be tested, record the blocker and smallest missing prerequisite.

## Preserve evidence and report accurately

Use [the acceptance matrix](assets/acceptance-matrix.csv), [defect report](assets/defect-report.md), and [verification report](assets/verification-report.md) as starting points. Keep completed project evidence in its authorized destination, outside this reusable skill.

Use these statuses consistently:

- `PASS`: the stated criterion was observed on the stated artifact/environment, with retrievable evidence.
- `FAIL`: the observed behavior contradicted the criterion.
- `PARTIAL`: some required assertions or configurations remain unsupported; state exactly which.
- `BLOCKED`: an identified dependency prevents execution or valid evaluation.
- `NOT_RUN`: the case was not executed; absence of evidence is not a pass.
- `NOT_APPLICABLE`: supply a scope-based reason; do not use it to hide an unavailable environment.

Keep host suite counts, installed-flow counts, comparison coverage, and release gate closure as separate measures with explicit denominators. Close a gate only when every required criterion is met or an authorized exception is recorded. Preserve an independent review's verdict until evidence warrants changing it; identify owner-generated observations as such.

Deliver a concise conclusion, reproducible defects, scope/limits, and next blockers. Include a standalone Markdown evidence index with actual `[label](URL)` links, artifact checksums, and restricted access appropriate to the evidence. Verify each link targets the intended file without making it public. Never claim a report was sent or a matrix updated unless that action succeeded.

Stop when the scoped criteria are sufficiently verified or the agreed budget is reached. Preserve a reproducible checkpoint and unresolved cases before ending. Do not start unrelated engineering work or extend a beta distribution from a QA request.
