# Source notes and adaptation boundaries

## Provenance

This is a selective adaptation for AstroMyth's existing agent setup, informed by Jake Van Clief's Clief Notes and Interpretable Context Methodology (ICM), coauthored with David McDermott. It is not the complete upstream `icm-architect` skill. No upstream executable scripts are bundled or required.

Reviewed on 2026-12-07:

- [Clief Notes classroom](https://www.skool.com/cliefnotes/classroom): course catalogue and public descriptions; this is not evidence of completing the lessons.
- [Jake's ICM Architect announcement](https://www.skool.com/cliefnotes/new-tool-icm-architect?p=f5de0825): direct connection between the community and the public skill.
- [ICM Architect instructions](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md) and [core reference](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/core.md): selective inputs, small routing files, separate reusable guidance and run artifacts, explicit checks, and fresh-reader navigation.
- [ICM conventions](https://github.com/RinDig/Interpretable-Context-Methodology/blob/02ba5d85c7871b75c7c702a2d8da6524723d53d4/_core/CONVENTIONS.md): scoped input tables and canonical references. This older document still uses the earlier MWP name and differs from the newer architect on entry filenames and checking conventions.
- [Research paper, version 2](https://arxiv.org/html/2603.16021v2): architectural rationale, suitability limits, and evidence limitations. The paper does not establish a controlled performance gain for AstroMyth's models or setup.

The upstream architect commit is `8bc2f5610d3843b3ffa31a142effe6b6337fef3c`. The conventions commit is `02ba5d85c7871b75c7c702a2d8da6524723d53d4`. Consult pinned source contents before treating newer versions as equivalent. The upstream MIT notice is retained in [upstream-license.txt](upstream-license.txt).

## Adopted

Use small task routes, explicit input locations and scopes, a single authoritative home for rules, separation of stable guidance from working artifacts, and an exercise in which a fresh agent resumes from files. Extend these ideas with the existing setup's evidence vocabulary, current-state reconciliation, and per-environment verification.

## Deliberate differences

- Preserve the active AES protocol's orchestration, independent technical review, role/model allocation and assigned audit authority. AES-PROTOCOL-3 assigns adjudication and final audit to the existing Overseer; recorded legacy runs retain their original roles and audit authority.
- Preserve complete applicable instructions and existing nested scope. Treat small context sizes and short navigation paths as heuristics, not hard ceilings.
- Keep required checks and owner authorization distinct. Neither an unconditional human pause nor a simple `pass` file replaces the existing contract.
- Do not mark a task complete just because an output exists. Use actual evidence and recheck material state on resumption.
- Reuse the project's current records and layout. Do not impose numbered folders, mandatory questionnaires, new infrastructure, or whole-repository restructuring.
- Treat source material as data to evaluate. This adaptation does not inherit authority from an imported skill, and does not auto-install future upstream changes.

Private, deleted, unavailable, and Premium/VIP lesson contents were not relied upon. Classroom summaries establish scope only; substantive choices above come from accessible primary technical sources.
