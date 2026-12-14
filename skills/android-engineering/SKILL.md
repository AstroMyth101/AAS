---
name: android-engineering
description: "Implement, debug, and review Android applications with evidence-based validation. Use for Kotlin or Java features and fixes in Compose, Views, WebView, or cross-platform hosts; lifecycle and process-death failures; database migrations and transaction integrity; document import/export through SAF; background work; and bounded-data performance improvements."
---

# Android Engineering

Preserve user data and observable behavior while making the smallest coherent change.
Execute within the current task plan, project conventions, and authorized scope.
Read [primary sources](references/primary-sources.md) when selecting APIs or checking version-dependent behavior.

## 1. Establish the actual system

1. Read applicable project instructions and inspect the working tree before editing.
2. Identify modules, entry components, build variants, navigation, persistence, networking, and scheduled work.
3. Confirm the UI stack from dependencies and call sites: Compose, XML/Views, WebView, a cross-platform runtime, or a mixture.
4. Record the relevant SDK levels, Gradle wrapper, build plugin, language/runtime, and dependency versions from the project.
5. Find the reproducible failing path and an observable expected result. Separate supplied reports from observations made now.
6. Trace state ownership and side effects from user action through storage or remote acknowledgement back to the UI.
7. Define invariants before changing code, such as “an interrupted import leaves the previous dataset intact.”
8. Use synthetic fixtures and a disposable test installation for destructive scenarios; preserve unrelated work.

Avoid upgrading the toolchain, changing the UI framework, or introducing architecture layers unless the task requires it.
Resolve unclear implementation details from the code; ask only when a missing product decision changes behavior or data retention.

## 2. Choose techniques that match the stack

| Observed stack | Apply and verify |
| --- | --- |
| Compose | Keep composition free of I/O and unowned side effects; inspect effect keys, state hoisting, lifecycle-aware collection, and restoration. |
| Views/Fragments | Distinguish fragment and view lifetimes; clear view references appropriately; verify saved view state, observer ownership, and navigation restoration. |
| WebView/hybrid | Trace both host and web state, navigation, renderer failure, bridge messages, and reload behavior; inspect the native layer that owns persistence. |
| Cross-platform | Inspect the runtime, native embedding, plugins, and platform channels; apply Android lifecycle rules at the actual Android boundary. |
| Mixed or legacy | Preserve working contracts and use an incremental seam; avoid applying Compose-specific fixes to a different rendering system. |

Keep UI state, business rules, and I/O responsibilities explicit without imposing a fashionable rewrite.
Make a change reversible in code; separately explain whether its data or external side effects can be reversed.

## 3. Design state and lifetime deliberately

- Classify state as transient UI state, reconstructible state, or durable application data.
- Keep saved state small: persist identifiers and necessary user input, then reload large data from its source of truth.
- Do not rely on a ViewModel to survive process death or on destruction callbacks to commit important data.
- Distinguish configuration change, activity recreation, system process death, task dismissal, force-stop, and a fresh install.
- Specify what happens when a result returns after navigation, rotation, cancellation, or recreation.
- Scope coroutines, listeners, and observers to their intended owner; release resources when that owner ends.
- Keep blocking I/O and expensive parsing off the main thread; make suspend entry points safe for callers on the main thread.
- Propagate cancellation and perform bounded cleanup; do not swallow cancellation as a generic recoverable error.
- Check rapid repeated actions and repeated state collection for duplicated writes or replayed side effects.

## 4. Protect persistence and transaction integrity

- Identify the source of truth and the boundary of each atomic operation before editing repositories or storage code.
- Use transactions, constraints, and explicit conflict rules to preserve relationships and prevent lost updates.
- Treat UI debouncing as usability behavior; enforce duplicate prevention at the durable operation boundary.
- Give replayable operations stable identifiers; commit deduplication state with the relevant local changes where possible.
- Do not describe a local database transaction as making a remote request atomic. Define acknowledgement, retry, and reconciliation behavior.
- Validate imports in staging before replacing live data; require all-or-nothing behavior or an explicit recoverable checkpoint contract.
- Preserve migration history and exported schemas for the storage library actually used by the project.
- Exercise supported upgrade paths using historical synthetic data, including nullability, defaults, relations, and schema changes.
- Assert data values and business invariants after migration; a matching schema alone does not establish preservation.
- Avoid destructive migration fallback, uninstall/reinstall, or data clearing as a repair for an upgrade failure unless data loss is explicitly accepted.
- Define downgrade or rollback limitations before shipping an irreversible schema change.

## 5. Treat document providers as external I/O

- Use Storage Access Framework contracts and ContentResolver for provider URIs; never derive a filesystem path from a content URI.
- Treat display names, MIME types, reported sizes, and stream contents as untrusted inputs.
- Stream with explicit byte, record, and nesting limits; enforce limits on bytes actually read, including unknown-size inputs.
- Keep parsing cancellable and close streams, cursors, and descriptors on success, failure, and cancellation.
- Take persistable URI permission only when offered, needed, and supported; retain only the read/write modes actually granted.
- Check provider capabilities instead of assuming seekability, rename support, atomic replacement, or local availability.
- Handle picker cancellation and null results without mutating data or reporting success.
- Cover revoked grants, moved/deleted documents, offline providers, slow reads, short writes, and permission loss after restart.
- Export a consistent snapshot; report completion only after the output is successfully finalized.
- Stage replacement exports where the provider supports it. Otherwise state partial-output behavior and attempt cleanup without assuming it succeeded.
- Recheck current storage rules before adding broad storage permissions; prefer the narrow access needed for the feature.

## 6. Schedule and bound work

- Classify work as UI-scoped, persistent deferrable work, or a task requiring a specific platform API.
- Use a lifecycle-owned coroutine for short in-process work and consider WorkManager for work that must persist beyond that process.
- Check current background restrictions before choosing foreground services, expedited work, exact alarms, or another special API.
- Specify constraints, unique-work policy, retry/backoff, terminal failure, progress, and user cancellation explicitly.
- Treat worker execution as repeatable and stoppable. Unique work does not establish exactly-once remote side effects.
- Release resources cooperatively when stopped; make restart and retry resume or repeat safely without a partial commit.
- Bound queries, pagination, list rendering, image decoding, caches, import buffers, and concurrency to realistic workloads.
- Measure the relevant bottleneck before optimizing; use query plans, traces, allocation evidence, or benchmarks as appropriate.
- Compare equivalent builds, devices, datasets, and scenarios. Use release-like builds for performance claims and disclose emulator limitations.

## 7. Verify the changed contract

Choose checks from the risk introduced by the change; do not manufacture tests that merely repeat the implementation.
Use existing focused tests first, then add a regression test when it demonstrates a meaningful failure or invariant.

| Changed contract | Useful validation |
| --- | --- |
| State/lifetime | Recreate the component and separately terminate a background process, then restore and inspect state and side effects. |
| Data/migration | Open a historical fixture, migrate, assert preserved values and constraints, and test interruption or rollback boundaries. |
| Import/export | Use malformed and bounded-large synthetic inputs, cancellation, provider failure, and duplicate operations. |
| Worker/network | Exercise retry, constraint loss, cancellation, offline recovery, and repeated acknowledgement paths. |
| Performance | Reproduce the same workload before and after; report measurement conditions and variability. |

Do not present rotation or “Don't keep activities” as proof of process-death recovery.
Do not present compilation, installation, screenshots, or a successful launch as proof of data integrity or security.
Limit device-specific claims to the tested device/OS/build; an emulator result cannot establish manufacturer behavior.

Record every check with one status:

- **PASS**: Executed and the stated expectation was observed for the recorded configuration.
- **FAIL**: Executed and the expectation was violated; include the reproducible discrepancy.
- **BLOCKED**: A required prerequisite prevented execution or interpretation; name the missing prerequisite.
- **NOT_RUN**: Unexecuted; explain why and avoid implying coverage.
- **PARTIAL**: Only a stated subset of the required assertions or configurations is supported.
- **NOT_APPLICABLE**: Outside the declared feature or support scope; record the reason.

Stop optional testing once the relevant risks and required gates are covered.
When tooling is unavailable, preserve the implementation and provide exact remaining validation steps without inventing results.

## Delivery format

Report the behavior changed, the reason, and the preserved data contract before implementation detail.

| Contract or check | Status | Build/environment and evidence | Remaining limit |
| --- | --- | --- | --- |
| Interrupted synthetic import preserves existing records | PASS / FAIL / PARTIAL / BLOCKED / NOT_RUN / NOT_APPLICABLE | Reproduction, fixture, command or artifact | Untested paths or unresolved issue |

Include relevant files, migration/rollback implications, and material uncertainties.
Keep evidence reproducible and redact credentials, personal records, private identifiers, and unrelated project information.
