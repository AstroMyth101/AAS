# Android compatibility report

Replace bracketed fields with observations. Keep unknown values explicit. This template contains no executed results.

## Scope and artifact

- Support claim and acceptance criteria: [devices, OS range, features, permitted delays, essential flows]
- Source revision and stack/toolchain: [revision, framework/plugins, build-tool versions]
- Artifact: [file, SHA-256, APK or delivered split set, package, version, build variant]
- SDK values: [minSdk], [targetSdk], [compileSdk]
- Distribution and upgrade case: [route, fresh/upgrade, signing relationship]
- Exclusions and reason: [unsupported or out-of-scope features]

## Observed environments

| Environment | Physical/emulated; exact model/image | Android/API; OEM version; public build/patch | Supported and loaded ABI; translation | Runtime page size; backcompat mode | Window/input/hardware | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | [observed] | [observed] | [observed] | [bytes; observed mode or unknown] | [observed] | [sanitized evidence] |

Do not include device transport identifiers, account details, or personal content.

## Checks

| Case | Environment + artifact | Preconditions and action | Acceptance criterion | Actual behavior and evidence | Status | Missing coverage or next step |
| --- | --- | --- | --- | --- | --- | --- |
| [case ID] | [E1 + checksum] | [reproducible steps] | [observable expectation] | [no observation yet] | NOT_RUN | [required setup] |

Use PASS, FAIL, PARTIAL, BLOCKED, NOT_RUN, or NOT_APPLICABLE with the definitions in SKILL.md.
Add separate rows for static ELF checks, ZIP alignment, 16 KB runtime execution, and 4 KB regression.
Add distinct rows for OS-only testing, target migration, supported ABIs, and any required form factors.
Record backcompat or other testing overrides; restore them and retain normal-configuration results.

## Finding

- Demonstrated result and exact covered scope: [evidence-backed statement]
- Failed cases and impact: [case IDs and user-visible consequence]
- Fixes and retests: [new artifact identity; relevant checks]
- Unverified scope and blocking prerequisites: [explicit limits]
- Primary documentation: [URL, section, access date]
