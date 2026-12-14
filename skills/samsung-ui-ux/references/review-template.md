# Samsung UI/UX review template

Use only conditions relevant to the product's supported experience. Replace examples and placeholders with observed evidence.

## Scope

- Task and observable successful outcome:
- App/build, existing stack, and product design constraints:
- Android/One UI versions and relevant capabilities:
- Window dimensions and mode; posture/display transition when applicable:
- Font size, Screen zoom, bold/contrast settings, theme, and locale:
- Navigation mode, Samsung Keyboard version/mode, and input accessories:
- Evidence available and configurations not available:

## Design decisions

| Decision | Task benefit | Tradeoff | Evidence needed or observed |
| --- | --- | --- | --- |
| Viewing/interaction arrangement | Specific task improvement | Initial content visibility or extra scroll | Suitable task and reachability observation |
| Header behavior | Preserves useful height | Less persistent context | Small window and keyboard-open check |
| Single/multiple panes | Reduces navigation or comparison effort | Pane width and readability | Resizing and selection continuity |
| Keyboard/input adjustment | Makes entry and correction operable | Layout/focus change | Actual IME and input-method check |

Retain only decisions actually considered. Do not describe aesthetic preference as an established usability benefit.

## Prioritized findings

| Priority | Defect and affected journey | Reproduction conditions | Change and rationale | Acceptance evidence |
| --- | --- | --- | --- | --- |
| Blocks completion / major friction / minor issue | Concrete observation | Exact relevant settings and actions | Smallest useful fix | Status |

## Focused verification

| Scenario | Expected observable result | Actual result and evidence |
| --- | --- | --- |
| Phone task with reachable actions | Complete with visible next action and acceptable effort | |
| Reduced height or enlarged content | Required content and actions remain operable | |
| Standard and relevant alternative keyboard modes | Edit, select, correct, and submit without hidden fields or lost input | |
| Button/gesture navigation | Predictable Back and retained work | |
| Relevant window/fold transition | Preserve selection, draft, and meaningful context | |
| Supported keyboard/mouse/pen route | Complete the same task using that input | |
| Accessibility and themes | Meaningful labels/focus, readable states, operable controls | |

Record measured time, actions, errors, and sample size only when collected. If comfort was not evaluated on a suitable device with a person, describe it as a design hypothesis.

## Delivery

Explain the product changes, why they help the selected task, actual verification, and remaining limits. Distinguish verified Samsung behavior from generic Android testing. Do not extrapolate one passing phone, emulator, keyboard mode, or One UI version to every Galaxy configuration.

Use PASS, FAIL, PARTIAL, BLOCKED, NOT_RUN, or NOT_APPLICABLE with the definitions in SKILL.md; keep unmet required checks visible.
