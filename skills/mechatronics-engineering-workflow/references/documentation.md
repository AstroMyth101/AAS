# GitHub Documentation & Engineering Reports

## README structure
1. Project summary (what it is, current status).
2. Hardware overview — link to/summarize the wiring table, don't duplicate it inline if it's tracked elsewhere.
3. Describe the build, upload, or commissioning procedure supported by the project's actual target and toolchain.
4. Current features and known limitations, stated plainly.
5. Safety notes relevant to anyone reproducing the build (e.g. actuator behavior on power-up, calibration required before first use).

## Release notes / changelog
- Group by Added / Changed / Fixed / Safety.
- Only describe behavior actually confirmed in the code or explicitly stated by the user — don't infer "improved reliability" or similar from a diff without evidence.
- Never state something was hardware-tested unless the user has confirmed that it was.

## Handoff documents
Include: system overview, current state (branch, last validated commit), confirmed-vs-assumed summary, open risks, safety-critical behavior that must be preserved by whoever picks this up next, and how to reproduce a build from scratch.

## PR / issue summaries
What changed, why, risk level, tests actually performed (named honestly, see `safety-constraints.md`), and a pointer to what a reviewer should specifically check.

## Formal engineering report tone
- Engineering register: precise, evidence-based, no hype or marketing language.
- Cite code, data, or measurements — not impressions.
- Keep results and interpretation visibly separate.
- State assumptions and their justification explicitly — the same discipline used everywhere else in this workflow.
