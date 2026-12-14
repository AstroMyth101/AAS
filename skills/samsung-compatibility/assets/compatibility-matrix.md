# Samsung compatibility report

Replace bracketed values with observations. All checks start unexecuted; omit private identifiers and personal content.

## Artifact and contract

- Application/stack and native integrations: [observed versions]
- Artifact: [SHA-256, package/version, variant, split set, source revision]
- SDKs: [minSdk], [targetSdk], [compileSdk]
- Promised flows, devices, and delivery tolerances: [explicit criteria]
- Distribution/upgrade route: [route and signing relationship]

## Environment

| ID | Physical/emulated; exact model | Android/API; One UI; public build/patch | Supported/loaded ABI; page size; compat mode | Relevant apps/providers and versions | Window/input/hardware |
| --- | --- | --- | --- | --- | --- |
| E1 | [observed] | [observed separately] | [observed or unknown] | [observed] | [observed] |

## Policy and restoration evidence

| Setting or prerequisite | Initial observed state | Authorized temporary state and purpose | Final observed/owner-confirmed state | Evidence or missing confirmation |
| --- | --- | --- | --- | --- |
| Auto Blocker / Maximum restrictions, if applicable | [observed or unknown] | [none or scoped change] | [observed or unknown] | [evidence] |
| Background/battery setting, if applicable | [observed or unknown] | [none or scoped change] | [observed or unknown] | [evidence] |

Keep installation, runtime behavior, and restored settings as separate results.
An instruction given to the owner is not proof of action; preserve unconfirmed restoration in the finding.

## Capability decisions

| Capability/mode | Required by product? | Exact device/software evidence | Include or exclude, with reason |
| --- | --- | --- | --- |
| [on-tablet / wired / wireless / PC DeX, profile, hardware] | [yes/no] | [official source plus observation] | [decision] |

Do not generalize capability from another model, tablet category, or earlier One UI release.

## Executed checks

| Case | Environment + artifact | Preconditions and action | Expected behavior/tolerance | Actual behavior and evidence | Status | Remaining coverage |
| --- | --- | --- | --- | --- | --- | --- |
| [case ID] | [E1 + checksum] | [reproducible steps] | [criterion] | [no observation yet] | NOT_RUN | [required setup] |

Use PASS, FAIL, PARTIAL, BLOCKED, NOT_RUN, or NOT_APPLICABLE as defined in SKILL.md.
Add separate relevant rows for install policy, My Files routes/providers, grants/cancellation/offline, Samsung Keyboard, navigation/insets, resizing, each supported DeX mode, and background delivery.
For native code, keep ELF checks, ZIP alignment, 16 KB execution, and 4 KB regression distinct.

## Finding

- Demonstrated scope and result: [bounded conclusion]
- Failures and practical impact: [case IDs]
- Fixes, rebuilt artifacts, and retests: [evidence]
- Excluded or unverified environments/flows: [reasons]
- Pending physical steps or restoration confirmation: [explicit state]
- Primary sources: [URL, relevant section, access date]
