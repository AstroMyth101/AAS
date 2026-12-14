---
name: samsung-ui-ux
description: Design, review, and improve app usability on Samsung Galaxy phones, tablets, foldables, and supported DeX configurations. Use for One UI reachability, adaptive window layouts, Samsung Keyboard and navigation behavior, accessibility settings, or touch, keyboard, mouse, and S Pen interaction reviews. Apply within the existing native or cross-platform stack while preserving the product's branding.
---

# Samsung UI/UX

Make the product comfortable to use in the relevant Galaxy environments. Apply One UI's useful interaction principles as design heuristics, then verify the app's own tasks and implementation.

## Establish the context

1. Identify the user task, starting state, successful outcome, existing visual identity, and authorized design or implementation scope.
2. Inspect the current framework, components, theme tokens, navigation, input handling, and state restoration before proposing a redesign.
3. Record relevant test conditions: app/build, Android and One UI versions, available window dimensions, font/display settings, navigation mode, keyboard version/mode, and supported input capabilities.
4. Use observed capabilities and documented support. Do not assume every Galaxy supports DeX, S Pen, the same cover-screen apps, or identical settings.
5. Select a small set of important journeys and conditions. Use synthetic records and preserve the user's data when exercising the app.
6. Consult [primary sources](references/sources.md). Treat Samsung design pages as guidance, and check current Android/framework documentation for implementation APIs and target-SDK behavior.

## Apply reachability deliberately

- Use an upper viewing region for orientation or summary and a comfortable interaction region for frequent actions when this improves a tall phone layout.
- Treat reachability as a hypothesis to evaluate with the task, grip, handedness, text size, and input method. A static screenshot cannot establish physical comfort.
- Keep frequent actions reachable without unnecessary hand repositioning; consider left- and right-handed use rather than assuming a single thumb zone.
- Let spacious headers collapse or simplify when scrolling, typing, rotating, enlarging text, or reducing the window. Preserve enough visible content to make the next action clear.
- Avoid fixed top gaps, a mandatory screen percentage, or a copied Samsung header height. Derive spacing from content, constraints, and runtime insets.
- Keep the first useful content and action discoverable. A large title is not an improvement if it pushes the task out of the initial viewport.
- Avoid placing unrelated global actions beside a destructive action merely to move both lower. Preserve clear grouping, labels, and sufficient target spacing.
- Check the tradeoff using completed tasks, target misses, scrolling, hand repositioning, and correction effort; do not invent numerical improvements.

| Context | Useful adaptation |
| --- | --- |
| Tall phone window | Consider a brief viewing area, reachable frequent controls, and a collapsible header. |
| Short window or open keyboard | Prioritize entry, feedback, and the next action; reduce decorative spacing. |
| Wide inner display or tablet window | Consider readable content widths and useful panes rather than stretching a phone screen. |
| Desktop or pointer-driven window | Prioritize resizable content, visible focus, contextual actions, and efficient keyboard/pointer operation. |

## Preserve the product and the task

- Retain the product's colors, typography, terminology, navigation meaning, and recognizable components where they remain usable.
- Adapt platform behavior without copying Samsung artwork, proprietary fonts, app identities, or every OEM component shape.
- Use concise action labels, visible selection, and clear information hierarchy. Explain errors where users can correct them.
- Keep data entry editable and preserve drafts, selections, and search filters. Do not overwrite user input to simplify a Samsung-specific layout.
- Provide coherent loading, first-use empty, no-match, offline, retry, and completion states; distinguish saved, pending, and confirmed results.
- Reduce repeated steps and unnecessary navigation while retaining safeguards appropriate to the action. Measure the same journey before and after changes.

## Adapt windows and folding transitions

- Base layout decisions on current window constraints, relevant posture/hinge information, and the task. Do not use a manufacturer or model-name check as a substitute for layout measurement.
- Test split-screen and pop-up resizing when supported, including a narrow window on a physically large device. Check intermediate sizes and transition boundaries.
- Use list/detail or supporting panes when they remove navigation effort and leave each pane usable. Choose pane widths from content and minimum usable space, not a universal ratio.
- Keep the selected record, draft text, scroll position, and navigation context stable when panes appear or disappear. Recreate the correct state after a configuration change.
- On supported foldables, exercise opening, closing, rotation, and relevant partially folded postures during a real task; verify continuity rather than only launch appearance.
- Do not assume an app can run on every cover display or that closing the device always continues the app. Record the behavior allowed by the actual device and settings.
- Use fold/hinge bounds and occlusion data where available. Keep essential controls away from an obstructed area and avoid splitting meaningful content across it.
- Add a posture-specific viewing/control arrangement only when it benefits the task. A simple settings list may need no special Flex mode design.
- Test DeX only where supported and relevant. Verify resizing, density/display transitions, captions/system bars, window activation, and restored work rather than assuming full-screen dimensions.

## Integrate One UI navigation and Samsung Keyboard

- Respect the user's button or gesture navigation mode and the available button arrangement. Do not encode a fixed Back-button position or navigation-bar height.
- Keep app gestures clear of system navigation regions. Verify Back behavior for the keyboard, sheets, dialogs, destinations, and pending edits, including predictive Back cancellation where supported.
- Read current system, cutout, gesture, caption, and IME insets through the existing stack. Coordinate inset consumption; do not add guessed keyboard padding to an already resized layout.
- Test Samsung Keyboard's available standard, one-handed, floating, and split modes when they affect the supported experience. Record which modes were actually exercised.
- Keep the focused field, correction message, and next action reachable as the keyboard appears, moves, changes size, or hides. A floating keyboard need not occupy a full-width bottom region.
- Check selection, paste, autofill, suggestions, composition, Next/Done actions, and multiline entry. A keyboard hint is not a guarantee about the keys or text received.
- Test the supported languages and formats, including real RTL text and mixed-direction input. Keep meaningful prefixes/leading zeros and avoid destructive formatting during composition.
- Compare another keyboard only when it helps isolate an observed defect. Do not require users to replace Samsung Keyboard or disable an accessibility setting as the product fix.

## Verify accessibility and visual comfort

- Test default and large font/display settings, then relevant combinations such as large text with Screen zoom. Include the maximum supported text size without assuming every model exposes identical steps.
- Check Bold font, High contrast fonts, and supported high-contrast keyboard settings where relevant. Verify custom-rendered text rather than assuming system preferences automatically modify it.
- Allow labels, buttons, list rows, dialogs, and panes to grow or reflow. Preserve the complete meaning of essential text; do not solve clipping by disabling scaling.
- Use Android's 48 × 48 dp touch-target recommendation as the touch baseline, with adequate separation. Evaluate denser pointer layouts separately without removing touch or assistive access.
- Measure contrast in the actual theme and state: ordinary text generally needs 4.5:1, qualifying large text 3:1, and essential non-text cues 3:1. Apply source definitions and exceptions, not a blanket test to decorative details.
- Test light/dark themes, any supported dynamic color, focus/selection/error states, and color-independent meaning. Do not force the OEM palette onto the product.
- Run TalkBack through the task and inspect labels, roles, values, errors, traversal, and focus restoration. Verify keyboard and Switch Access routes for essential actions.
- Expose alternatives to gesture-only actions and persistent access to important feedback. Avoid repeated announcements, unexpected focus moves, and motion that ignores supported user preferences.
- Use [accessibility and settings references](references/sources.md#accessibility-and-settings) to identify relevant conditions; screenshots and automated scans alone do not prove accessibility.

## Support applicable input methods

- For hardware keyboards, verify logical Tab/arrow traversal, visible focus, activation, text editing, shortcuts, and dismissal without traps.
- Keep app shortcuts discoverable and avoid taking over operating-system shortcuts. Preserve a visible or accessible alternative for important commands.
- For mouse/trackpad, check click targets, hover feedback, scrolling, text selection, and context menus. Do not make hover the sole route to essential content.
- For S Pen or another supported stylus, verify precise pointing and handwriting/editing where used. Add pressure, hover, button, or eraser behavior only when hardware support and the task justify it.
- Keep pen and touch behavior compatible when users alternate between them. Offer a conventional route to actions that otherwise require a particular accessory.
- For useful drag-and-drop workflows, show valid destinations and outcomes, preserve cancellation, and provide an accessible alternative. Do not introduce the feature solely because a large screen exists.

## Implement in the existing stack

| Stack | Focus the change on |
| --- | --- |
| Compose or Views | Existing components, adaptive constraints, window/inset handling, semantics, focus, and state restoration using compatible Android APIs. |
| Flutter or React Native | Framework layout/semantics/text scaling, supported Android integration, and observed keyboard/navigation behavior. Verify the native result. |
| Hybrid or WebView | Responsive web controls and focus, coordinated with the Android container's keyboard, insets, Back, and window lifecycle. |

Avoid requiring a Samsung-specific SDK for ordinary layout or input behavior. Use an OEM API only for a necessary capability with verified availability, fallback behavior, and current documentation. Do not prescribe framework migration as a UI fix.

## Validate and deliver

1. Complete the selected common, correction, and interruption journeys in the changed build using the intended input method.
2. Recheck reachability and density under the selected phone, resized, folded, or DeX conditions. State which configurations were unavailable or unsupported.
3. Recheck the affected keyboard, navigation, scaling, theme, RTL, and assistive-technology cases. Prefer focused checks that resolve the identified risks.
4. Record task completion, actions, errors, and timing with sample size and conditions. Describe comfort improvements as hypotheses unless observed with suitable user/device evidence.
5. Use [the review template](references/review-template.md) to report prioritized defects, changes and rationale, actual evidence, sources for platform claims, and remaining limits.
6. Separate an app defect, a device-specific observation, an untested possibility, and a design preference. Do not generalize one tested configuration to every Galaxy or One UI version.

Record each acceptance check as PASS, FAIL, PARTIAL, BLOCKED, NOT_RUN, or NOT_APPLICABLE. Use PASS only for an observed criterion, PARTIAL for explicit incomplete coverage, BLOCKED for a missing prerequisite, NOT_RUN for unexecuted checks, and NOT_APPLICABLE only with a scope-based reason. Retain failed required checks in the conclusion.
