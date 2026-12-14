# AAS — AstroMyth Agent Skills

AAS (AstroMyth Agent Skills) is a collection of reusable agent skills maintained by AstroMyth.

| Skill | Purpose |
| --- | --- |
| [epistemic-confidence](skills/epistemic-confidence/SKILL.md) | Match confidence to evidence and record the limits of verification. |
| [agent-report-discipline](skills/agent-report-discipline/SKILL.md) | Report what changed, what was tested, and which decisions still belong to the owner. Install alongside epistemic-confidence. |
| [docker-safety](skills/docker-safety/SKILL.md) | Review container mounts, port exposure, and cleanup scope. Includes a loopback-only Compose example. |
| [mechatronics-engineering-workflow](skills/mechatronics-engineering-workflow/SKILL.md) | Review firmware, control logic, and wiring while distinguishing configured behavior from physical evidence. |
| [claude-skill-compat](skills/claude-skill-compat/SKILL.md) | Inspect a Claude Code skill before adapting it to another host. Includes a portable manifest checker. |
| [agent-routing](skills/agent-routing/SKILL.md) | Select an eligible worker and handle unavailability or interrupted work using the task's constraints. |
| [codex-runtime](skills/codex-runtime/SKILL.md) | Compare an installed CLI's capabilities with current Codex guidance and report what was actually verified. |
| [workspace-context](skills/workspace-context/SKILL.md) | Organize task-scoped context and durable handoffs; reconcile current evidence when resuming work. Includes optional context-map and handoff templates. |
| [android-engineering](skills/android-engineering/SKILL.md) | Implement Android features with lifecycle, persistence, migration and platform-aware design. |
| [android-compatibility](skills/android-compatibility/SKILL.md) | Qualify API levels, ABIs, memory page sizes and adaptive window configurations. |
| [android-ui-ux](skills/android-ui-ux/SKILL.md) | Review task flows, adaptive layouts, accessibility, localization and input behavior. |
| [android-security](skills/android-security/SKILL.md) | Verify data protection, permissions, import boundaries, recovery and signing continuity. |
| [android-qa](skills/android-qa/SKILL.md) | Test installed workflows and maintain traceable acceptance evidence and defects. |
| [samsung-compatibility](skills/samsung-compatibility/SKILL.md) | Check One UI installation policy, providers, background behavior and supported device modes. |
| [samsung-ui-ux](skills/samsung-ui-ux/SKILL.md) | Adapt interaction and accessibility to Galaxy devices while preserving product identity. |
| [samsung-remote-test-lab](skills/samsung-remote-test-lab/SKILL.md) | Prepare bounded remote Galaxy testing with verified access, scoped evidence and cleanup. |

Copy the chosen directory from 'skills' to the skill directory used by your agent host. Preserve its references and scripts.

## Android and Samsung workflows

Select the skills needed for the task instead of loading the whole collection. Start with Android Engineering for implementation, Android QA for verification, and the relevant security, compatibility or UI skill for the affected behavior. Add Samsung guidance when One UI, Galaxy hardware or Samsung service behavior matters.

These skills work with the application's existing stack and the agent host's existing orchestration. They do not supply hardware access, test accounts, an Android SDK or a lab reservation. Keep project-specific targets, credentials, device identifiers and evidence in the project's authorized workspace. The Remote Test Lab skill requires a permitted bounded session before it can execute device work.

Each skill includes primary-source references and concrete reporting requirements. Optional templates are starting points; replace examples with observed results and keep unexecuted cases explicit.

## License

Copyright 2026 AstroMyth. Licensed under the [Apache License 2.0](LICENSE).

Third-party adaptations retain their attribution and licence notices. See [Workspace Context source notes](skills/workspace-context/references/source-notes.md) for the selected ICM concepts and upstream MIT notice.
