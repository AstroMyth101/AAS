---
name: android-compatibility
description: Diagnose and verify Android application compatibility across OS/API levels, SDK targets, ABIs, 4 KB and 16 KB memory pages, hardware features, permissions, and screen configurations. Use for compatibility audits, SDK migrations, install or launch failures, native SDK upgrades, and device support claims in native or cross-platform Android apps.
---

# Android Compatibility

Produce a bounded compatibility finding tied to an exact artifact and observed environments.
Work within the active session's tools, permissions, and project conventions; never assume a device or service is available.
Use [the matrix template](assets/compatibility-matrix.md) and consult [primary sources](references/primary-sources.md) for version-sensitive rules.
If available, use `android-qa` for execution and `samsung-compatibility` for One UI-specific investigation; load only what the task needs.

## 1. Establish the application and support contract

1. Read project instructions; identify the Android module, build variants, dependency locks, packaging, and existing tests.
2. Identify the stack: Kotlin/Java with Views or Compose, Flutter, React Native, .NET, Unity, or another framework.
3. Locate the source of Android settings and native plugins in that stack; avoid treating generated files as the permanent fix.
4. State the promised devices, OS range, distribution route, essential flows, and acceptance criteria. Mark unconfirmed requirements explicitly.
5. Record framework/runtime, plugin, AGP, Gradle, JDK, NDK, and third-party SDK versions where relevant.
6. Record artifact checksum, package/version, source revision, variant, signing relationship for upgrades, and delivered split set.
7. Inspect the merged manifest and packaged artifact; source configuration alone does not establish what was shipped.

Keep these [SDK settings](https://developer.android.com/build) separate:

| Setting | Meaning for compatibility | Verify |
| --- | --- | --- |
| `minSdk` | Lowest declared installation API | Manifest, dependency requirements, and execution on the supported minimum |
| `targetSdk` | Opt-in boundary for many platform behaviors | Packaged value and the matching target-gated change lists |
| `compileSdk` | APIs available to the compiler | Toolchain support, runtime guards, and any needed desugaring |

Do not assume raising `compileSdk` raises the device OS, backports APIs, or exercises a new target behavior.
Check newer APIs with runtime API guards or documented compatibility libraries; exercise the fallback on an older OS.

## 2. Observe each environment before assigning results

- Record exact model or emulator image, Android release/API, OEM software version if relevant, public build ID, and patch level.
- Record supported ABIs, ABI actually delivered/loaded, runtime page size, physical/emulated status, and translation if present.
- Record window dimensions/density, navigation mode, locale/font scale, relevant hardware, and test-specific system settings.
- Select the intended authorized target explicitly; populate `ANDROID_TEST_DEVICE` privately from the observed selection, never the first device discovered, and do not publish its value.
- On that target, use supported device tools or these read-only probes; record unknown values as unknown:

```sh
adb -s "$ANDROID_TEST_DEVICE" shell getprop ro.build.version.sdk
adb -s "$ANDROID_TEST_DEVICE" shell getprop ro.build.id
adb -s "$ANDROID_TEST_DEVICE" shell getprop ro.product.cpu.abilist
adb -s "$ANDROID_TEST_DEVICE" shell getconf PAGE_SIZE
```

Interpret page-size output as bytes: `4096` means 4 KB; `16384` means 16 KB.
Do not infer ABI, page size, OS, or available features from a product family, screenshot, or emulator skin.

## 3. Choose a risk-based matrix

Select representative boundaries rather than claiming coverage from one convenient emulator.

| Axis | Select cases that exercise |
| --- | --- |
| OS and target | Minimum supported API, relevant behavior boundaries, intended newer OS; current and proposed target separately |
| Native delivery | Each promised ABI, actual split delivery, 4 KB/16 KB environments where supported |
| Form factor | Compact and expanded windows, rotation, split screen, resizing, fold posture if applicable |
| Lifecycle | Cold/warm start, activity recreation, process death, interrupted work, supported upgrade paths |
| Permissions and storage | Fresh grant, denial, revocation, picker cancellation, unavailable providers, persisted access |
| Hardware and services | Required/optional feature absence, runtime availability, permission changes, relevant service dependencies |
| Presentation and input | Insets, gesture/three-button navigation, keyboard, text scaling, supported locales and accessibility |

Explain omissions and distinguish a representative sample from the full supported population.
Retain useful existing coverage; add tests only where they resolve a specific compatibility risk.

## 4. Separate OS changes from target migrations

1. Read both the **all apps** and **apps targeting this API** change lists for each relevant release in [primary sources](references/primary-sources.md).
2. Test the existing artifact on the new OS to isolate OS-wide changes before attributing a failure to the target upgrade.
3. Build the proposed target change separately; record changed dependencies, compatibility flags, and other confounders.
4. Use available compatibility toggles to isolate a documented change; record and restore their state, then retest normal settings.
5. Check affected permissions, notifications, background work, foreground services, storage, intents, and non-SDK dependencies.
6. Exercise edge-to-edge insets and supported back callbacks for the actual OS/target pair; test back cancellation as well as completion.

Review [Android 16 large-screen changes](https://developer.android.com/about/versions/16/behavior-changes-16) for target API 36 on displays with smallest width at least 600 dp.
Review [Android 17 target changes](https://developer.android.com/about/versions/17/behavior-changes-17) before relying on the earlier temporary resizability opt-out; check documented exceptions.
Measure the available window, preserve state during recreation, and check clipping, controls, dialogs, and content after resizing.
Do not present an orientation lock or a temporary compatibility opt-out as demonstrated adaptive behavior.

## 5. Verify native ABI and page-size compatibility

Follow the current [16 KB guide](https://developer.android.com/guide/practices/page-sizes) and [ABI reference](https://developer.android.com/ndk/guides/abis).

1. Inventory all delivered native libraries, including framework engines, plugins, transitive SDKs, and feature splits.
2. Inspect every relevant ELF/ABI with Android's checker or NDK tools; verify `PT_LOAD` alignment of at least `2**14` and current documented RELRO constraints.
3. Check ZIP alignment separately for uncompressed native libraries in every delivered APK:

```sh
zipalign -c -P 16 -v 4 app-release.apk
```

4. Inspect bundle-generated APKs as well as local output; an AAB configuration flag is not final-artifact evidence.
5. Follow source-recommended AGP/NDK settings; update incompatible prebuilt libraries and eliminate hardcoded page-size assumptions.
6. Install and exercise native paths on a verified 16 KB runtime; regress 4 KB environments where supported.
7. Record page-size compatibility mode. A launch in backcompat mode does not establish native 16 KB readiness.

A successful build, ZIP check, or 4 KB launch cannot establish 16 KB runtime compatibility.
If the matching runtime is unavailable, report static findings separately and mark runtime validation BLOCKED.

## 6. Run, diagnose, and retest the promised behavior

- Install the identified artifact or matching split set and verify package/version; preserve user data and use an authorized disposable fixture for destructive cases.
- Exercise essential flows, delayed native loading, lifecycle recovery, and feature-specific paths; launch alone is only a smoke check.
- Check [hardware features](https://developer.android.com/guide/practices/compatibility) at runtime; use optional manifest declarations and graceful fallbacks where appropriate.
- Do not equate store filtering with runtime hardware validation, permission grants with sensor availability, or an x86 emulator with an ARM device.
- Capture expected versus actual behavior, reproducible steps, timestamps, relevant sanitized logs, and screenshots where helpful.
- Classify failures as installation, packaging/native loader, OS/target behavior, dependency, capability, UI/lifecycle, or external service issues.
- Change one relevant cause at a time; rebuild, identify the new artifact, and rerun the failing case plus affected regressions.

## 7. Report only demonstrated scope

| Result | Use when |
| --- | --- |
| PASS | The named check met its acceptance criteria on the recorded environment and artifact |
| FAIL | An executed check violated a criterion; include observed evidence |
| BLOCKED | A required prerequisite, capability, permission, artifact, or environment prevented execution |
| NOT_RUN | The planned check has not been executed |
| PARTIAL | Only specified portions or combinations were exercised; list the missing coverage |
| NOT_APPLICABLE | Outside the declared support or feature scope, with an explicit reason |

Keep applicability separate: explain excluded cases; do not label them PASS.
Do not hide a failed required case inside a PARTIAL summary or turn missing evidence into success.
Return the scoped finding, environment/artifact matrix, key evidence, smallest justified fixes, and remaining limitations.
State exactly which devices, OS/target combinations, ABIs, page sizes, and flows the conclusion covers; avoid a blanket Android-compatible verdict.
