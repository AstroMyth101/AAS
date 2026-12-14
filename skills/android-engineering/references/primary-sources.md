# Android engineering primary sources

Verified on 2026-12-14. Open the relevant source when applying it; this list is a navigation aid, not a frozen API contract.
Match examples to the project's installed versions before copying code. Do not upgrade a working stack merely because a current guide uses newer APIs.

## Architecture, state, and concurrency

| Official source | Use it to check |
| --- | --- |
| [Recommendations for Android architecture](https://developer.android.com/topic/architecture/recommendations) | State ownership, separation of concerns, lifecycle-aware collection, and guidance that should be adapted to the app. |
| [Save UI states](https://developer.android.com/topic/libraries/architecture/saving-states) | The different lifetimes of ViewModel state, saved state, and persistent data; small restoration payloads. |
| [Processes and app lifecycle](https://developer.android.com/guide/components/activities/process-lifecycle) | Process importance, background execution, and why a process can disappear without a final application callback. |
| [Best practices for coroutines in Android](https://developer.android.com/kotlin/coroutines/coroutines-best-practices) | Main-safe work, dispatcher injection, coroutine ownership, cancellation, and testable asynchronous code. |
| [Build an offline-first app](https://developer.android.com/topic/architecture/data-layer/offline-first) | Local sources of truth, queued writes, synchronization, retries, and conflict resolution. |

## Persistence and provider access

| Official source | Use it to check |
| --- | --- |
| [Migrate your Room database](https://developer.android.com/training/data-storage/room/migrating-db-versions) | Schema history, migration paths, data assertions, and destructive fallback consequences; match the Room version in the project. |
| [Test and debug your database](https://developer.android.com/training/data-storage/room/testing-db) | Database validation on Android and the difference between in-memory tests and persisted upgrade paths. |
| [Access documents and other files from shared storage](https://developer.android.com/training/data-storage/shared/documents-files) | Content URIs, persistable grants, provider flags, unknown sizes, and access revocation after document changes. |

## Scheduling and performance

| Official source | Use it to check |
| --- | --- |
| [Task scheduling with WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent) | Persistent work, constraints, and scheduling semantics. |
| [Managing work](https://developer.android.com/develop/background-work/background-tasks/persistent/how-to/manage-work) | Unique work policies, cancellation, stop signals, and resource cleanup. |
| [Background tasks overview](https://developer.android.com/develop/background-work/background-tasks) | Selecting the right execution mechanism for the use case and current platform limits. |
| [Paging library overview](https://developer.android.com/topic/libraries/architecture/paging/v3-overview) | Bounded data loading, retry behavior, and integration with the actual presentation stack. |
| [App performance guide](https://developer.android.com/topic/performance/overview) | Measurement tools, startup/rendering/memory analysis, and choosing benchmarks for the observed bottleneck. |

## Recheck before implementation

- Recheck target-SDK behavior changes, storage restrictions, foreground-service requirements, and background-work limits for the tested OS.
- Recheck build-tool compatibility and library APIs against the repository's versions; current samples may target another generation.
- Preserve the distinction between a platform guarantee, a library policy, an engineering design choice, and observed device behavior.
- Record the source date and tested configuration when a result depends on a changing rule or implementation.
