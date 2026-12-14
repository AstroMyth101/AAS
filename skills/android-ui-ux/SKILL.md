---
name: android-ui-ux
description: Design, review, and improve Android app usability and visual interfaces in the existing native or cross-platform stack. Use for Android task flows, forms, navigation, adaptive layouts, accessibility, typography, themes, localization, keyboard behavior, or UI implementation reviews in Compose, Views, Flutter, React Native, or hybrid apps.
---

# Android UI/UX

Improve the user's ability to finish a task accurately, quickly, and comfortably. Preserve the product's identity and implementation stack; connect each visual change to an observable usability outcome.

## Establish the task and evidence

1. Identify the main user task, entry point, successful outcome, and likely interruption or failure. Use existing requirements and artifacts before asking questions.
2. Inspect the relevant screens, components, navigation, state ownership, localization resources, and design tokens. Distinguish a design review from an authorized implementation task.
3. Record the app/build, Android and target SDK versions, UI framework and relevant library versions, window dimensions, locales, and input/accessibility conditions needed to reproduce findings.
4. Choose a small set of representative journeys: the common path, correction of an invalid entry, and recovery from an interruption. Use synthetic content.
5. Define measurable acceptance criteria before changing the interface: completion, time, actions, errors, retries, focus continuity, or preserved drafts. Compare the same task and conditions.
6. Read [sources](references/sources.md) for the topic being changed. Recheck current official documentation for version-sensitive APIs; do not paste a newer API into an older dependency set.

## Work within the existing stack

| Stack | Implementation approach |
| --- | --- |
| Compose | Prefer suitable Material/Foundation controls; inspect their actual semantics, state, window constraints, and insets. Extend defaults only for a demonstrated need. |
| Android Views | Use suitable widgets, accessible labels and focus properties, flexible layout resources, and current window/inset APIs. Keep a sound Views implementation. |
| Flutter or React Native | Use the framework's layout, text scaling, semantics, and focus facilities; verify the Android result and any native keyboard/navigation bridge. |
| WebView or other hybrid UI | Use semantic web controls and responsive layout, then verify focus, Back, keyboard, and insets through the native host. Distinguish CSS units from Android dp. |

Select the smallest useful implementation change. Do not prescribe a Compose migration, library replacement, or redesign merely because a different stack appears in a source example.

## Simplify the journey

- Put the next meaningful action where the user expects it; keep its label specific to the result.
- Remove redundant entry, repeated choices, and unnecessary full-screen transitions. Keep confirmation where the cost of an accidental action justifies it.
- Reuse known values with an editable default; make assumptions visible when they affect the result.
- Preserve context across list/detail, search, filters, dialogs, and return navigation. Restore the relevant item and scroll position.
- Distinguish navigation from actions. Keep the current destination, selected item, and pending changes understandable.
- Prefer progressive disclosure for infrequent options, but keep essential actions discoverable without a hidden gesture.
- Treat fewer taps as one signal. Include typing effort, errors, readability, and recovery before claiming a faster workflow.

## Make entry and correction reliable

- Use persistent field labels, clear units, examples only when helpful, and an explicit indication of required or optional fields. A placeholder alone is not a label.
- Match keyboard/input hints to the data, while supporting paste, autofill, selection, hardware keyboards, and input method editor (IME) composition.
- Separate editable text from validated domain values. Permit useful intermediate input instead of rewriting the field after every keystroke.
- Define accepted numeric, date, phone, and identifier formats. Use locale-aware display/parsing where appropriate; preserve meaningful leading zeros and prefixes in identifiers.
- Test documented international formats with synthetic values, such as `8.5`, `8,5`, and `٨٫٥`. Never silently reinterpret an ambiguous value or assume the UI language fixes every format.
- Validate at an appropriate point, commonly blur or submission; avoid interrupting composition or announcing an error on every character.
- Place a useful correction beside the relevant field, expose the error to accessibility services, and preserve the user's original entry and unrelated fields.
- Keep errors editable. If submission fails, explain what happened, what remains saved, and the next available action.
- Prevent accidental duplicate submission without trapping the user in an unexplained disabled state. Preserve a route to cancel, retry, or edit when the operation allows it.

## Design the whole state model

| State | Required user experience |
| --- | --- |
| Initial load or refresh | Show meaningful progress without inventing a percentage; retain usable existing content when possible. |
| First-use empty | Explain what belongs here and provide the appropriate first action. |
| No search/filter matches | Preserve the query and offer an understandable way to change or clear it. |
| Offline or stale data | Distinguish cached content from current results; retain drafts and explain available offline actions. |
| Failure or conflict | Preserve work, show an actionable explanation, and make retry or resolution explicit. |
| Submitting or success | Show the real operation state; distinguish queued work from confirmed completion. |
| Restricted capability | Explain the affected feature and available alternative without blocking unrelated tasks. |

Keep feedback perceptible without relying only on color, animation, sound, haptics, or a short-lived toast. Avoid moving controls or stealing focus as data arrives.

## Adapt to the available window

- Make layout decisions from the current app window and local component constraints, not a phone/tablet label, manufacturer, physical diagonal, or orientation alone.
- Use window size classes for broad layout choices; consider height as well as width. A wide but short window may not support the same structure as a tall one.
- Test either side of each layout transition and intermediate sizes. Include resizing, split-screen, landscape, and display scaling where relevant.
- Use additional space for useful list/detail, supporting panes, or readable content widths; do not stretch text and controls across a large display by default.
- Keep navigation meaning and selection stable when changing between one and multiple panes. Preserve edits and scroll state through configuration changes.
- Respect fold/hinge information when available, and avoid placing essential controls in occluded regions. Add posture-specific layouts only when they improve the task.
- Apply [adaptive guidance](references/sources.md#layout-and-window-behavior) through APIs compatible with the project; do not hardcode a documented example's proportions as a universal rule.

## Expose meaning and usable focus

- Verify the accessibility tree as well as the rendered screen. Provide meaningful names, roles, values, selected/checked states, errors, progress, and actions for custom controls.
- Hide purely decorative content from assistive traversal. Avoid duplicate labels on text and its containing control; group related content only when individual actions remain reachable.
- Keep screen-reader traversal logical and concise; use headings and pane/dialog context where helpful. Distinguish keyboard focus from accessibility focus.
- Keep focus stable after updates, resizing, validation, and dismissal; return it to a meaningful control. Do not reset it on every render.
- Offer an accessible alternative to drag, swipe, long-press, and other gesture-only operations. Make the same task possible with TalkBack and Switch Access.
- Provide visible keyboard focus and operable controls using appropriate Tab, arrow, Enter/Space, and dismiss behavior. Avoid keyboard traps.
- Announce important state changes without a stream of repetitive live-region updates. Ensure critical feedback remains available long enough to act on.
- Use [stack-specific accessibility references](references/sources.md#accessibility-baselines) and inspect what the running Android app actually exposes.

## Preserve legibility, targets, and themes

- Use Android's 48 × 48 dp touch-target recommendation as a baseline for touch controls, with sufficient spacing. Measure the interactive area, not only the drawn icon; prevent overlapping expanded targets.
- Treat density for precise pointer input as a separate design decision. Keep touch and assistive routes usable in interfaces that support several input methods.
- Apply contextual contrast checks: ordinary text generally needs 4.5:1, qualifying large text 3:1, and necessary control/graphic cues 3:1 against adjacent colors. Use the definitions and exceptions in the [baseline sources](references/sources.md#accessibility-baselines).
- Check actual normal, selected, focused, error, and disabled presentations in light/dark themes and any supported dynamic palette. Do not use color alone to communicate a state.
- Respect system font and display settings. Use sp for native text and the framework's supported scaling mechanisms; test large settings, including 200% font scaling where supported.
- Let labels, buttons, rows, and dialogs reflow. Do not fix clipped text by disabling scaling, shrinking required text, or truncating critical instructions.
- Account for non-linear font scaling rather than manually multiplying every text dimension by a single factor. Respect reduced-motion preferences when supported.

## Integrate keyboard, system navigation, and insets

- Keep the focused field, associated error, and next action reachable with the IME open. Check scrolling, nested sheets, landscape, and keyboard dismissal.
- Use current system, cutout, gesture, caption-bar, and IME insets as appropriate. Coordinate consumption across components to avoid doubled padding or obscured controls.
- Test both gesture and button navigation. Keep app gestures from competing with system edges; do not reserve guessed status-bar or keyboard heights.
- Give Back predictable behavior across keyboard, modal, destination, and unsaved-edit states. Verify predictive Back completion and cancellation where supported.
- Preserve drafts through Back/forward navigation and interruptions according to the product's stated save model. Do not silently discard input to simplify layout changes.
- Recheck [inset and navigation guidance](references/sources.md#layout-and-window-behavior) against the app's target SDK and installed framework.

## Check localization and RTL

- Externalize user-facing text, including errors and accessibility labels. Use plural and locale formatting facilities rather than concatenated sentences.
- Use start/end layout concepts and mirror directional navigation appropriately. Do not mirror logos, text content, or non-directional imagery indiscriminately.
- Test a real RTL locale with mixed-direction names, numbers, units, and identifiers; forced RTL alone does not verify translation or bidirectional text handling.
- Include long labels and large text in both directions. Verify order, text selection, cursor movement, and screen-reader output in forms.

## Verify and deliver

1. Complete the chosen journeys in the changed build; record actual results and conditions. If only mockups or code are available, label runtime checks untested.
2. Combine targeted layout inspection with TalkBack, keyboard/Switch Access, contrast measurements, and focused automated checks where available. Screenshots and aesthetic quality do not prove accessibility.
3. Check the relevant narrow/wide windows, font/display scales, light/dark themes, locales, and loading/error/offline states; select combinations based on risk rather than producing an exhaustive unrelated matrix.
4. Recheck the affected failure case after the fix. Keep evidence free of personal content and state the tested sample size before reporting performance improvements.
5. Use [the review template](references/review-template.md) to report prioritized findings, the change, its rationale, acceptance evidence, and remaining limits. Distinguish observed defects from hypotheses and preferences.

Record each acceptance check as PASS, FAIL, PARTIAL, BLOCKED, NOT_RUN, or NOT_APPLICABLE. Use PASS only for an observed criterion, PARTIAL for explicit incomplete coverage, BLOCKED for a missing prerequisite, NOT_RUN for unexecuted checks, and NOT_APPLICABLE only with a scope-based reason. Retain failed required checks in the conclusion.
