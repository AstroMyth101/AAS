---
name: samsung-compatibility
description: Investigate and verify Android app behavior on exact Samsung Galaxy and One UI environments. Use for Samsung-specific installation or Auto Blocker issues, My Files and URI access, Samsung Keyboard, background delivery, split screen, DeX, foldables, and optional profile or hardware integrations in native or cross-platform apps.
---

# Samsung Compatibility

Produce an evidence-based finding for named Samsung configurations and application flows.
Use the active session's tools and permissions; do not assume a physical device, remote lab, account, or particular menu exists.
Use [the compatibility matrix](assets/compatibility-matrix.md) and [primary references](references/primary-sources.md).
If available, use `android-compatibility` for platform/native investigation and `samsung-remote-test-lab` when an authorized lab is needed; keep this workflow usable on its own.

## 1. Establish the exact scope

- Identify the stack, Android integration layer, native plugins/SDKs, and source of platform configuration.
- Record the final artifact checksum, package/version, variant, signing relationship for upgrades, and delivered split set.
- Record `minSdk`, `targetSdk`, and `compileSdk` separately; inspect the merged manifest and final package.
- Observe exact model/model code, Android release/API, One UI version, public firmware build, and relevant patch level.
- Observe supported and loaded ABI, runtime page size, and any native translation or page-size compatibility mode.
- Record physical/emulated status, relevant app/provider versions, navigation mode, window configuration, and test settings.
- Populate `ANDROID_TEST_DEVICE` privately from the observed authorized target; verify page size with `adb -s "$ANDROID_TEST_DEVICE" shell getconf PAGE_SIZE` or an equivalent supported probe.
- Keep private transport identifiers, account details, and personal files out of evidence.

Do not infer the software build, page size, capabilities, or ownership from a phone name or prior context.
An AOSP emulator with a Galaxy skin does not execute One UI and cannot establish Samsung-specific behavior.
Preserve Android baseline coverage: real installation, essential flows, OS/target changes, and native ABI/page-size checks on matching runtimes.
Inspect native transitive dependencies and ELF plus ZIP alignment; a 4 KB launch cannot prove 16 KB support. See [Android's page-size guide](https://developer.android.com/guide/practices/page-sizes).

## 2. Diagnose installation policy before changing application code

1. Record the exact installation route, artifact, prompt/error, and whether the problem is download access, installation, update, or launch.
2. Distinguish package/signature/SDK/ABI failures from unknown-source permissions, Auto Blocker, enterprise policy, and other protection decisions.
3. Observe Auto Blocker and Maximum restrictions settings when applicable; never assume a default from the One UI version.
4. Consult [Samsung's current guidance](https://www.samsung.com/us/support/answer/ANS10003636/) for the exact software and observed screen.

Treat Auto Blocker as an installation/USB policy layer, not proof that a package is malicious or that an installed app is secure.
It can block sideloaded applications and USB commands; successful installation does not establish runtime compatibility or security.
Prefer an already-authorized distribution route that preserves protection settings when available.
Do not silently disable protections, bypass management policy, or treat test access as permission for unrelated setting changes.

If a legitimate test requires owner-controlled physical steps:

- Explain the observed blocker and narrow temporary change; obtain any missing authorization for that change.
- Have the authorized owner/operator use the actual device UI; adapt to observed labels rather than insisting on a universal menu path.
- Record confirmed initial settings, the intended artifact/route, and the temporary state before retrying.
- Restore the original protection settings after the test; verify or obtain explicit confirmation of their final state.
- Record installation, runtime testing, and restoration as separate outcomes. Instructions to re-enable protection are not evidence that it was re-enabled.

Mark inaccessible or unconfirmed steps BLOCKED or PARTIAL; never claim that the device is now secure.

## 3. Verify My Files and document-provider behavior

Test the app's picker/import/export route and any supported **Open with** or **Share** route from My Files separately.
Record My Files/provider versions and the chosen storage type; local, removable, and cloud locations are not interchangeable.
Use synthetic documents and only already-authorized providers; lack of a cloud account is missing coverage, not a local import failure.

Apply the [Storage Access Framework contract](https://developer.android.com/training/data-storage/shared/documents-files):

- Treat `content://` URIs as provider handles; use `ContentResolver` streams/file descriptors rather than inventing filesystem paths.
- Check the actual action, MIME type, returned grants, and provider capabilities; take persistable access only when offered and needed.
- Copy to app-controlled temporary storage only when a downstream library requires a file; close resources and handle failed or partial copies.
- Reopen after process recreation/reboot when persistence is promised; handle lost grants, moved/deleted files, and `SecurityException` by requesting reselection.
- Treat picker/provider cancellation as a normal outcome; preserve current user work and avoid false success messages.
- Exercise offline/unavailable providers, removable-storage loss, empty or large files, unknown size, Unicode names, and incorrect MIME claims as relevant.
- Verify export contents and error recovery; do not silently overwrite data or report success before the write completes.

Read [Samsung's My Files guidance](https://www.samsung.com/us/support/answer/ANS10002531/) for available locations and device-specific UI; it does not replace the Android URI contract.

## 4. Exercise keyboard, navigation, and system UI

- Use the installed Samsung Keyboard where in scope; record its version, language, and standard/floating/split mode when available.
- Check focus, composition/autocorrect, paste, emoji, supported RTL/localized number entry, and hardware-keyboard input where promised.
- Verify IME show/hide, field visibility, scrolling, dialog placement, and state preservation during rotation or window resizing.
- Test gesture and three-button navigation where supported, including keyboard dismissal, modal dismissal, back cancellation, and committed navigation.
- Check status/navigation bar insets, cutouts, edge-to-edge controls, text scaling, and touch targets in the actual window.
- Use the stack's supported insets and back APIs or bridges; inspect the actual OS/target gates before changing callbacks or manifest flags.

Consult [Android 16 target behavior](https://developer.android.com/about/versions/16/behavior-changes-16) and the corresponding documentation for other tested releases.
Do not attribute a framework bug or target-gated Android behavior to One UI merely because it was first observed on Samsung.

## 5. Verify resizing and DeX only where supported

Check [Samsung's current DeX support information](https://www.samsung.com/us/support/answer/ANS10001955/) for the exact model, OS/One UI, connection mode, and accessories.
Treat on-tablet DeX, wired external-display DeX, wireless DeX, and DeX for PC as separate capabilities; not all Galaxy tablets support each mode.
Do not infer continuing DeX for PC support from older model compatibility; Samsung excludes One UI 7 and later from that mode.
Record unsupported capabilities as exclusions with evidence, or as a failed requirement if the product explicitly promises them.

On available, authorized configurations:

- Test split screen, pop-up windows, drag resizing, rotation, maximize/minimize, and fold/unfold transitions where present.
- Preserve navigation, forms, selection, scroll position, and ongoing work through recreation and focus changes.
- Check pointer, keyboard/tab focus, scrolling, shortcuts, and drag/drop only for supported application interactions.
- For DeX, exercise display attachment/detachment, window movement, density changes, input routing, and activity resumption.
- Treat a successful phone-screen test as phone-screen evidence; obtain separate evidence for the promised DeX mode.

Review Android's large-screen target changes and temporary opt-out limits; do not assume orientation restrictions will remain effective.

## 6. Define and measure background delivery

State what must happen, under which conditions, and within what tolerance: immediate user-visible work, eventual sync, periodic work, or an alarm.
Identify the actual scheduler/service/push mechanism and its platform permissions before recommending settings changes.
Read [Samsung Application Management](https://developer.samsung.com/mobile/app-management.html) and [Android Doze/App Standby](https://developer.android.com/training/monitoring-device-state/doze-standby).

- Record power saving, app battery restrictions, sleeping/deep sleeping membership, notification state, network state, and relevant OS permissions.
- Compare foreground, background, screen-off/idle, reconnect, and reboot cases only where the stated delivery contract requires them.
- Separate app process death, user force-stop, Android power management, and Samsung sleeping policy; they are different test conditions.
- Capture scheduled, started, completed, and notification times with enough context to explain delay, loss, duplication, or recovery.
- Treat Never sleeping as one setting, not a guarantee of delivery; validate the actual mechanism and remaining platform restrictions.
- Keep baseline settings intact unless changes are authorized; record changes and restore them after the controlled comparison.

Do not promise exact delivery from a best-effort mechanism or infer reliability from one successful notification.

## 7. Cover optional profiles and hardware deliberately

Test Secure Folder, work profiles, Knox integrations, or profile-crossing intents only when the product and authorized environment require them.
Observe profile-local installation, data/URI access, permissions, notifications, and policy boundaries; do not weaken management controls to force a pass.
Check advertised hardware at runtime and test absence/failure fallbacks; S Pen, biometrics, NFC, USB accessories, sensors, and display output vary by model.
Do not add Samsung-specific branches when documented Android APIs and capability checks suffice.

## 8. Return bounded results

Use PASS for an executed criterion met, FAIL for an observed violation, BLOCKED for a missing prerequisite, NOT_RUN for unexecuted cases, and PARTIAL for explicitly incomplete coverage.
Use NOT_APPLICABLE only for a justified exclusion from the declared scope. Keep exclusions separate and justified; retain every failed required case in the summary.
Report the exact model, Android/API, One UI/build, ABI/page size, artifact, flow, settings, and evidence for each result.
Separate diagnosed app defects, platform behavior, installation policy, unsupported capabilities, and unverified hypotheses.
Include fixes and retest evidence, missing physical steps, and unverified restoration state when relevant.
Never turn one device, emulator, successful installation, or partial run into a blanket Samsung-compatible verdict.
