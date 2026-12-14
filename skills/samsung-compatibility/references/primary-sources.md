# Samsung compatibility primary sources

Verified on 2026-12-14. Reopen current official documentation and match it to the exact observed model/software.
Samsung regional pages can differ; menus, model lists, defaults, and connection capabilities are not permanent constants.
Use the page for evidence about platform policy; use an actual run for evidence about the application.

| Topic | Primary source and use |
| --- | --- |
| Auto Blocker and Maximum restrictions | [Samsung support](https://www.samsung.com/us/support/answer/ANS10003636/): installation and USB restrictions, version differences, and variable settings UI |
| My Files | [Samsung support](https://www.samsung.com/us/support/answer/ANS10002531/): file locations, removable/cloud storage, and model/software caveats |
| Document-provider contract | [Android Storage Access Framework](https://developer.android.com/training/data-storage/shared/documents-files): URI access, provider capabilities, persistence, and lost access |
| Background policy | [Samsung Application Management](https://developer.samsung.com/mobile/app-management.html): sleeping/deep sleeping behavior and exceptions |
| Android power management | [Doze and App Standby](https://developer.android.com/training/monitoring-device-state/doze-standby): restrictions independent of Samsung's settings |
| DeX mode/model support | [Samsung DeX support](https://www.samsung.com/us/support/answer/ANS10001955/): distinguish cable, wireless, and PC modes and software exclusions |
| Tablet DeX behavior | [Use DeX on a Galaxy tablet](https://www.samsung.com/us/support/answer/ANS10003426/): inspect current tablet-specific modes and UI |
| Android SDK meanings | [Configure your build](https://developer.android.com/build): separate minimum, target, and compilation APIs |
| Edge-to-edge, back, and large-screen behavior | [Android 16 target changes](https://developer.android.com/about/versions/16/behavior-changes-16) and [Android 17 target changes](https://developer.android.com/about/versions/17/behavior-changes-17): verify OS/target conditions and opt-out limits |
| Native page sizes | [16 KB support](https://developer.android.com/guide/practices/page-sizes): native dependencies, ELF and ZIP checks, actual runtime, and backcompat mode |
| Runtime capabilities | [Android device compatibility](https://developer.android.com/guide/practices/compatibility): feature declarations, filtering, and capability checks |

For a keyboard, profile, accessory, or proprietary SDK issue, retrieve that component's current official documentation after identifying its actual version and capability.
Do not use community anecdotes, an emulator skin, or a marketing family name as certification evidence.
If documents and observed behavior conflict, preserve the discrepancy with build-specific evidence and avoid a universal conclusion.
