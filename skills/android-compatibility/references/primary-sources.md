# Android compatibility primary sources

Verified on 2026-12-14. Reopen the relevant official page before applying a version-sensitive rule.
Treat release status, store requirements, toolchain defaults, and compatibility exceptions as changeable.
Record the page, relevant section, and access date in the actual project report.

| Question | Primary source |
| --- | --- |
| What do compile, minimum, and target SDK settings control? | [Configure your build](https://developer.android.com/build) |
| What is the manifest contract for SDK support? | [uses-sdk](https://developer.android.com/guide/topics/manifest/uses-sdk-element) |
| How do feature declarations and runtime checks differ? | [Device compatibility overview](https://developer.android.com/guide/practices/compatibility) and [uses-feature](https://developer.android.com/guide/topics/manifest/uses-feature-element) |
| Which ABIs and native delivery rules apply? | [Android ABIs](https://developer.android.com/ndk/guides/abis) |
| How are native ELF, APK ZIP alignment, toolchains, runtime page size, and backcompat checked? | [Support 16 KB page sizes](https://developer.android.com/guide/practices/page-sizes) |
| Which Android 16 changes apply without retargeting? | [Android 16: all apps](https://developer.android.com/about/versions/16/behavior-changes-all) |
| Which Android 16 changes require the target boundary? | [Android 16: target API 36](https://developer.android.com/about/versions/16/behavior-changes-16) |
| Which Android 17 changes require the target boundary? | [Android 17: target API 37](https://developer.android.com/about/versions/17/behavior-changes-17); follow its all-apps and release-notes links for the tested build |
| How should document access and grants be handled? | [Storage Access Framework documents](https://developer.android.com/training/data-storage/shared/documents-files) |
| Which background restrictions need separate coverage? | [Doze and App Standby](https://developer.android.com/training/monitoring-device-state/doze-standby) |

Do not interpret the versioned examples as a permanent list of current releases.
For another OS/API, find that release's official all-apps and target-gated documentation and check release status.
Consult the framework or SDK vendor's own release notes for a specific native dependency; the platform documentation cannot certify that dependency.
Keep documentation claims separate from measurements of the actual artifact and environment.
