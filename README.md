# Agent Skills

Reusable agent skills maintained by AstroMyth.

| Skill | Purpose |
| --- | --- |
| [epistemic-confidence](skills/epistemic-confidence/SKILL.md) | Match confidence to evidence and record the limits of verification. |
| [agent-report-discipline](skills/agent-report-discipline/SKILL.md) | Report what changed, what was tested, and which decisions still belong to the owner. Install alongside epistemic-confidence. |
| [docker-safety](skills/docker-safety/SKILL.md) | Review container mounts, port exposure, and cleanup scope. Includes a loopback-only Compose example. |
| [mechatronics-engineering-workflow](skills/mechatronics-engineering-workflow/SKILL.md) | Review firmware, control logic, and wiring while distinguishing configured behavior from physical evidence. |
| [claude-skill-compat](skills/claude-skill-compat/SKILL.md) | Inspect a Claude Code skill before adapting it to another host. Includes a portable manifest checker. |
| [agent-routing](skills/agent-routing/SKILL.md) | Select an eligible worker and handle unavailability or interrupted work using the task's constraints. |
| [codex-runtime](skills/codex-runtime/SKILL.md) | Compare an installed CLI's capabilities with current Codex guidance and report what was actually verified. |

Copy the chosen directory from 'skills' to the skill directory used by your agent host. Preserve its references and scripts.

## License

Copyright 2026 AstroMyth. Licensed under the [Apache License 2.0](LICENSE).
