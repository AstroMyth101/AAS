---
name: claude-skill-compat
description: Inspect a Claude Code skill before adapting it to Codex or another agent host. Identify manifest, tool, permission, script, and path assumptions and verify the adapted workflow.
---

# Claude skill compatibility

Read the skill's manifest and referenced resources from its own directory. Identify the outcome each Claude-specific operation provides and find an authorized equivalent in the target host. Distinguish “the new host discovered the skill” from “the workflow succeeded.”

| Source behavior | What to check in the target host |
| --- | --- |
| Shell or web tool | Available executable, shell semantics, working directory, network access, and output format |
| User question or approval | Whether the host can actually obtain the required decision before proceeding |
| Agent delegation | Role selection, permitted context and independent execution. A required independent reviewer cannot be silently replaced with the original worker. |
| Hooks or connectors | Trigger timing, configured server, data access, and permission boundaries |
| Resources relative to the skill | Resolve from the skill directory, including when discovery uses a link or junction |
| Workspace entry instructions | Verify discovery, precedence, nested scope, and imports in the actual host. A renamed file or pointer is not proof that its instructions are loaded. Preserve host-specific rules and use one shared rule source only where the adapter is verified. |

The optional [manifest checker](scripts/check_skills.py) inventories a directory without running its skills. It requires Python 3.9+ and PyYAML. Run `python scripts/check_skills.py PATH_TO_SKILLS` from this skill's directory. It prints JSON with folder names, declared names, issues, and Claude-specific tool markers. It checks YAML structure, required fields and duplicate names. Tool markers are review hints. Exit code 1 means a structural issue was found.

For an adaptation, preserve the original when possible. Before editing a linked directory, establish whether it is shared with the source installation. Put host-specific changes in a separate copy or wrapper if the source must retain its behavior. Validate discovery in the target host and try a small representative task, recording any unavailable dependency. See [Claude Code skills](https://code.claude.com/docs/en/skills) for the source host's format.
