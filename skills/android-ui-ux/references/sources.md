# Android UI/UX sources and interpretation

Verified against public primary documentation on 2026-12-14. Reopen the relevant source when choosing an API or relying on version-specific behavior. These links support design and engineering decisions; they do not establish that a particular app passes accessibility or store requirements.

## Layout and window behavior

| Primary source | Use it for | Interpretation |
| --- | --- | --- |
| [Use window size classes](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes) | Broad layout breakpoints based on the app window | Consider width and height, and changes during resizing or folding. Device type does not determine the current window class. |
| [Adaptive do's and don'ts](https://developer.android.com/develop/adaptive-apps/guides/adaptive-dos-and-donts) | Adaptive implementation choices | Resolve API names against the installed library. Documentation pages can be updated at different times. |
| [Responsive/adaptive design with Views](https://developer.android.com/develop/ui/views/layout/responsive-adaptive-design-with-views) | Flexible Views layouts and pane/resource alternatives | Preserve an existing Views stack; select resources and constraints for available space. |
| [Adaptive app quality guidelines](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality) | Relevant window, posture, and external-input checks | This replaces and extends the former large-screen guidance. Select tests that match supported app capabilities; do not claim a quality tier from a screenshot. |
| [About window insets in Compose](https://developer.android.com/develop/ui/compose/system/insets) | System bars, cutouts, gestures, captions, and the IME | Treat insets as runtime information. Coordinate component ownership instead of accumulating guessed padding. |
| [Edge-to-edge with Views](https://developer.android.com/develop/ui/views/layout/edge-to-edge) | Native Views overlap handling and target-SDK behavior | Evaluate the actual Android version and target SDK; use the documented implementation path for the project. |
| [Predictive Back](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture) | Custom back handling and gesture cancellation | Prefer framework navigation behavior where appropriate; verify the full journey, not just the animation. |

Avoid freezing an implementation to a helper name from a documentation example. Read the API reference and release information for the dependency actually in use before selecting the compatible API.

## Accessibility baselines

| Primary source | Use it for | Interpretation |
| --- | --- | --- |
| [Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/apps) | Android text contrast, target sizing, and descriptions | Android recommends at least 48 × 48 dp for touch. Its text guidance uses 4.5:1 for text below 18 sp, or bold text below 14 sp; qualifying larger text uses 3:1. Do not equate Android sp/dp with CSS units. |
| [Android design accessibility](https://developer.android.com/design/ui/mobile/guides/foundations/accessibility) | Vision, motor access, non-color cues, and input alternatives | Use 3:1 for necessary non-text cues and test Switch Access and TalkBack workflows. Default design tokens still need verification in context. |
| [Compose API defaults](https://developer.android.com/develop/ui/compose/accessibility/api-defaults) | Built-in semantics and expanded touch areas | An icon's drawn bounds need not match its hit area. Reserve enough layout space to avoid overlapping targets; do not assume defaults survive custom modifiers. |
| [Compose semantics](https://developer.android.com/develop/ui/compose/accessibility/semantics) | Headings, role/state, errors, progress, panes, custom actions | Inspect merging and custom semantics, especially when a visual component contains several actions. Prefer concise announcements. |
| [Accessible apps with Views](https://developer.android.com/guide/topics/ui/accessibility/views/apps-views) | Views labels and controls | Use the Views-specific implementation path; avoid duplicate descriptions for text that is already spoken. |
| [Test accessibility](https://developer.android.com/guide/topics/ui/accessibility/testing) | TalkBack, Switch Access, tools, and user testing | Automated checks and visual review are incomplete evidence. Complete important journeys with the relevant access methods. |
| [Views accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/views/testing-views) | Scanner, hierarchy inspection, lint, and automated checks | Use suitable project tools and targeted regressions. A static layout check cannot observe every runtime issue. |
| [Android 14 font scaling](https://developer.android.com/about/versions/14/features#accessibility) | Non-linear scaling and 200% font-size testing | Specify native text in sp; avoid single-factor pixel conversion assumptions. Test the supported system maximum and actual resulting layout. |
| [W3C explanation of non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) | Meaningful controls, states, adjacent colors, and exceptions | The 3:1 rule concerns information needed to identify controls and understand graphics; inactive controls and some essential presentations have exceptions. This explanation is informative, not a complete compliance assessment. |

Use target dimensions as a starting floor, not a guarantee of usability. Closely packed controls, moving targets, obscure labels, and difficult gestures can still make a task fail. Record the measured contrast pair and state, not an unsupported blanket claim that a palette is accessible.

## Entry, internationalization, and theme

| Primary source | Use it for | Interpretation |
| --- | --- | --- |
| [Configure Compose text fields](https://developer.android.com/develop/ui/compose/text/user-input) | Field state, input transformations, keyboard configuration, and editing | Choose APIs compatible with the installed Compose version. Preserve cursor, selection, and composition when introducing formatting. |
| [Language and locale resolution](https://developer.android.com/guide/topics/resources/multilingual-support) | Locale fallback and formatting conventions | Prefer locale-aware formatters over hardcoded number/date strings. UI language, region, and accepted input policy are separate decisions. |
| [Support languages and cultures](https://developer.android.com/training/basics/supporting-devices/languages) | Bidirectional text, layout mirroring, and per-app language | Test real RTL text and mixed content; do not treat all icons or all strings as mirrorable. |
| [Implement dark theme](https://developer.android.com/develop/ui/views/theming/darktheme) | Theme resources and light/dark behavior | Preserve system preference or a deliberate app setting. Validate custom illustrations, state colors, and embedded web content separately. |
| [Material 3 text-field guidance](https://m3.material.io/components/text-fields/guidelines) | Material component design reference | Apply when Material matches the product; use current component documentation for implementation. This page may require a browser to inspect its full content. |

## Cross-platform implementation entry points

- [Flutter accessibility](https://docs.flutter.dev/ui/accessibility): use Flutter's supported semantics, scaling, and input mechanisms, then check the Android experience with TalkBack and actual system settings.
- [React Native accessibility](https://reactnative.dev/docs/accessibility): inspect Android-specific behavior of roles, state, grouping, and focus. Identical props do not imply identical behavior across operating systems.
- For another framework, locate its maintained official accessibility and Android integration documentation. Carry over the task acceptance criteria rather than substituting native Compose code.

## Evidence boundaries

Treat these as engineering recommendations unless a source and the task establish an applicable formal requirement. Separate visual inspection, semantics inspection, automated results, assistive-technology execution, and user-study results. Report unsupported environments as untested; do not turn missing access into a passing claim.
