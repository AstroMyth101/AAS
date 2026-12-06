---
name: codex-runtime
description: Determine what an installed Codex CLI supports and how that compares with current official documentation. Use for version-specific commands, configuration questions, execution boundaries, and integration troubleshooting.
---

# Codex runtime verification

Identify the surface the user means: the command-line client, an editor integration, or an application. Evidence from one surface establishes behavior for that surface. Record the installed version, operating system and working directory only to the level necessary to reproduce the finding. Keep personal path components out of shared reports.

## Check the installation

1. Locate the executable. Use `Get-Command codex` on PowerShell or `command -v codex` on a POSIX shell. If multiple installations are present, identify which one the user's shell resolves.
2. Run `codex --version` and `codex --help`. For a particular command listed in that help, inspect its own help, such as `codex exec --help`. A documented flag and an accepted flag are different observations. Successful help output establishes the advertised interface.
3. If the question depends on execution, select the smallest test that exercises it with the user's permissions. A test of argument parsing does not establish that model access, authenticated services, or file writes work. Use a disposable project for state-changing tests when appropriate. Do not open credential files to determine whether a feature exists.
4. For configuration, distinguish user settings, project settings, command-line overrides, and host-enforced restrictions using evidence for the active release. Avoid copying an entire profile or environment into a report.
5. Compare findings with the [official CLI reference](https://developers.openai.com/codex/cli/reference/) or the [official Codex repository](https://github.com/openai/codex). For version-dependent behavior, consult the matching release or tag if available. Record the date and version when documentation and the installed behavior differ.

## Example

A user asks whether a CI script can rely on a flag. Inspect the CI image's installed version and the relevant subcommand's help. If the flag is documented online but absent there, report those two facts separately. State whether a representative invocation ran and what it demonstrated. A check on a developer laptop is evidence for that installation only.
