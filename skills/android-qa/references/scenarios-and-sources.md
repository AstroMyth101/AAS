# QA scenario selection and primary references

Select cases from the changed behavior and risk. This is an original procedure; linked documentation supplies platform facts. Check current documentation and installed library versions before adopting APIs or commands.

## High-value scenario map

| Area | Observe | Failure and boundary cases |
| --- | --- | --- |
| Record entry | Visible save, correct computed state, persistent result | Double tap, invalid number/date, cancel, back, long/localized text |
| Import | Actual system picker, provider URI, preview and committed state | Cancel, offline provider, moved file, missing grant, truncated/oversized input, wrong format |
| Export | Chosen destination, successful close, independently readable output | Cancel, no space, provider failure, interrupted write, duplicate name, sensitive plaintext exposure |
| Round trip | Independent expected record count, values, links, totals | Currency precision, time zones, Unicode, deleted/archived objects, unsupported schema |
| Persistence | Correct state after reopen under each tested transition | Process death, reboot, disk pressure, interrupted transaction; keep these distinct |
| Migration | Previous schema's known data preserved correctly | Failure injection, no partial commit, recovery path, retry without duplicate migration |
| Credentials/keys | Explicit recovery result under supported lifecycle | Key invalidation, absent key after restore, denied authentication; avoid testing on real user data |
| Background work | Defined scheduling behavior and user-visible status | Reboot, process exit, OS restrictions, cancellation, duplicate or overdue work |
| UI | Complete task with usable controls and preserved input | Narrow/expanded window, font scale, theme, RTL, keyboard overlay, talkback and focus |
| Diagnostics | Stable code, relevant environment and no private values | Exception paths, provider filenames/URIs, clipboard, screenshots and log bundles |

For a finance-like synthetic fixture, independently specify decimal precision, rounding, transfer conservation, and record counts. Do not take expected values from the same implementation being tested. Keep synthetic values generic and avoid embedding project limits or owner information in the skill.

## Primary-source map

- [Testing strategies](https://developer.android.com/training/testing/fundamentals/strategies): select test scope by feedback value and fidelity, with manual tests where useful.
- [What to test](https://developer.android.com/training/testing/fundamentals/what-to-test): distinguish local and device tests, exercise edge cases, and avoid using coverage as the only quality measure.
- [UI Automator](https://developer.android.com/training/testing/other-components/ui-automator): cross-process interaction with app and system UI. Check installed API generation before using current examples.
- [Storage Access Framework](https://developer.android.com/training/data-storage/shared/documents-files): system-mediated document selection, content URIs and access grants.
- [Test accessibility](https://developer.android.com/guide/topics/ui/accessibility/testing): combine assistive-technology checks and automated assistance.
- [Macrobenchmark overview](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview): measure larger interactions using an appropriate benchmarkable build and controlled environment.
- [Android Debug Bridge](https://developer.android.com/tools/adb): select the intended target and inspect connection state before commands.

Treat the case map as engineering judgment, not a claim that Google requires every case for every edit. Report actual verification; these references do not certify an app.
