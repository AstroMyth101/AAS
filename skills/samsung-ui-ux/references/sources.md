# Samsung UI/UX sources and interpretation

Verified against public primary documentation on 2026-12-14. Recheck version-sensitive behavior for the project's Android/framework versions and the actual supported Galaxy configuration. Samsung pages can describe particular generations or regions; a public page's availability does not make every example a current API requirement.

## One UI design principles

| Primary source | Use it for | Interpretation |
| --- | --- | --- |
| [One UI overview](https://developer.samsung.com/one-ui/index.html) | Task focus, natural interaction, visual comfort, responsiveness | Apply the principles to the product's task and identity. Treat them as design guidance rather than a mandate to imitate Samsung apps. |
| [Basic layout](https://developer.samsung.com/one-ui/layout/basic.html) | Viewing and interaction regions, reachability, content grouping | Use spacious viewing areas only when the available height and task benefit. The skill does not prescribe fixed empty space, title height, or screen percentages. |
| [Designing for large screens](https://developer.samsung.com/one-ui/largescreen-and-foldable/intro.html) | Useful panes, contextual placement, drag and drop, multitasking | Consider content and available window size before adopting example proportions. A larger physical display can still host a small app window. |
| [Designing for foldables](https://developer.samsung.com/one-ui/largescreen-and-foldable/designing_for_foldable.html) | Continuity, responsive layouts, posture-related placement | Preserve the user's position and work across supported transitions. Verify actual cover-screen and posture capabilities instead of extrapolating from a diagram. |

Treat older One UI guideline PDFs, screenshots, dimensions, and component artwork as historical design context when encountered. Do not turn a legacy sample into a current Android implementation rule. The product's established branding and actual task evidence remain decision inputs.

## Accessibility and settings

| Primary source | Use it for | Interpretation |
| --- | --- | --- |
| [One UI accessibility introduction](https://developer.samsung.com/one-ui/accessibility/intro.html) | Permanent, temporary, and situational accessibility needs | Include restricted dexterity and one-handed situations without assuming all users share one grip or input method. |
| [Focus order](https://developer.samsung.com/one-ui/accessibility/focus-order.html) | Logical traversal, grouping, visible focus, and continuity | Verify actual TalkBack and keyboard behavior. Grouping must not hide independent actions. |
| [Layout and typography](https://developer.samsung.com/one-ui/accessibility/layout-and-typo.html) | Text resizing, clipping, and target spacing | The guidance discusses resizing to 200%; test the device's available settings and actual app behavior rather than imposing a particular settings-screen scale. |
| [Color and contrast](https://developer.samsung.com/one-ui/accessibility/color-contrast.html) | Non-color cues and small/large text contrast | Follow current Android size/scaling definitions for native implementation. Do not infer accessibility from a palette or dark-theme screenshot alone. |
| [Samsung font settings](https://www.samsung.com/us/support/answer/ANS10001360/) | Font size/style, Bold font, and High contrast fonts | Options and effective sizes vary by software and device. Test custom rendering explicitly; do not require downloading fonts. |
| [Samsung display settings](https://www.samsung.com/us/support/answer/ANS10001572/) | Screen zoom and related display/layout options | Test font and display adjustments separately and in relevant combinations. Menu names and availability vary. |
| [Samsung Keyboard settings](https://www.samsung.com/us/support/answer/ANS10001592/) | Keyboard size, languages, and standard/one-handed/floating/split modes | These describe Samsung Keyboard, not every installed IME. Record the version and modes used in a reproduction. |
| [Galaxy tablet keyboard](https://www.samsung.com/us/support/answer/ANS10002016/) | Wider-window keyboard layouts and supported handwriting options | Verify available modes and accessory behavior for the target configuration; do not assume every tablet exposes every option. |
| [Samsung Navigation bar](https://www.samsung.com/us/support/answer/ANS10002427/) | Buttons, gestures, configurable ordering and positioning | Use runtime insets and system navigation behavior. Settings vary; do not hardcode the documented default button position. |

Do not copy regional support instructions as universal menu paths. Test conditions should describe the effective setting and resulting behavior, not require a particular sequence of Settings taps.

## Android implementation and cross-platform references

| Primary source | Use it for | Interpretation |
| --- | --- | --- |
| [Android window size classes](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes) | Window-based adaptive decisions | Consider current width and height as they change. Resolve the implementation API against the installed library. |
| [Adaptive app quality guidelines](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality) | Relevant resizing, display, posture, keyboard, pointer, and stylus checks | Select a task-appropriate subset and state what was actually tested; do not claim certification from this review. |
| [Android accessibility](https://developer.android.com/guide/topics/ui/accessibility/apps) | Touch target and text contrast baselines | For Android touch targets, start at 48 × 48 dp. Use Android's text-size definitions when applying its 4.5:1 and 3:1 contrast guidance. |
| [Android design accessibility](https://developer.android.com/design/ui/mobile/guides/foundations/accessibility) | Necessary non-text contrast and alternative interaction | Check essential visual cues and accessible action routes in the actual product. |
| [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing) | Manual assistive-technology checks and tool limits | Complete journeys with TalkBack and relevant switch/keyboard access; static checks are complementary evidence. |
| [Compose window insets](https://developer.android.com/develop/ui/compose/system/insets) | IME, system bars, gesture areas, cutouts, and window captions | Use runtime data, including resized/desktop windows. |
| [Views edge-to-edge](https://developer.android.com/develop/ui/views/layout/edge-to-edge) | Insets and target-SDK-related native behavior | Maintain the existing Views implementation when appropriate. |
| [Predictive Back](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture) | Back handling and cancellation | Verify the stack's supported path and preserve the correct navigation state. |
| [Samsung DeX optimization](https://developer.samsung.com/samsung-dex/modify-optimizing.html) | Conceptual relationship to Android windowing, input, and configuration changes | This guide contains legacy examples. Verify current APIs and supported configurations elsewhere; do not copy its historic SDK assumptions, metadata, or device lists as current requirements. |
| [Flutter accessibility](https://docs.flutter.dev/ui/accessibility) | Framework semantics, text scaling, and input | Carry the same task checks into Flutter; inspect the Android result. |
| [React Native accessibility](https://reactnative.dev/docs/accessibility) | Framework roles/state/grouping and Android behavior | Use supported APIs for the installed version and inspect the native accessibility tree. |

## Evidence boundaries

A screenshot can reveal clipping, spacing, hierarchy, and some visual-state defects. It cannot demonstrate one-handed reach, keyboard/IME behavior, focus traversal, continuity through folding, or successful TalkBack use. A generic emulator can help test dimensions and Android behavior; label Samsung-specific behavior untested until observed in an appropriate environment.

Use the linked design guidance to propose changes, implementation documentation to choose supported APIs, and task execution to assess results. Record disagreement or missing evidence explicitly instead of treating a source screenshot as an acceptance test.
