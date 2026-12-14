# Android security primary sources

Verified on 2026-12-14. Reopen relevant documentation when applying a control; APIs, deprecations, target-SDK behavior, and OWASP test status change.
Use these sources to select and interpret controls, not to assert that following a checklist certifies an application.

## Requirements and test selection

| Primary source | Use it to check |
| --- | --- |
| [OWASP MASVS](https://mas.owasp.org/MASVS/) | Relevant storage, cryptography, authentication, network, platform, code, resilience, and privacy requirements. |
| [OWASP MASTG](https://mas.owasp.org/MASTG/) | Testing methods and the distinction between requirements and evidence. |
| [MASTG test index](https://mas.owasp.org/MASTG/tests/) | Current Android test applicability, maturity, and status; do not treat placeholders as completed procedures. |

## Keys, storage, and recovery

| Primary source | Use it to check |
| --- | --- |
| [Android Keystore system](https://developer.android.com/privacy-and-security/keystore) | Key isolation, permitted uses, authentication, per-key hardware properties, and hardware limitations. |
| [KeyGenParameterSpec.Builder](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder) | Exact authentication and invalidation behavior for the configured parameters and API level. |
| [Cryptography](https://developer.android.com/privacy-and-security/cryptography) | Platform cryptographic facilities, algorithm/provider guidance, and compatibility considerations. |
| [Back up user data with Auto Backup](https://developer.android.com/identity/data/autobackup) | Inclusion/exclusion, OS/target differences, cloud backup, device transfer, and currently supported transfer formats. |
| [OWASP cryptographic key storage](https://mas.owasp.org/MASTG/knowledge/android/MASVS-STORAGE/MASTG-KNOW-0047/) | Key-storage threat analysis and why storing a key securely is distinct from encrypting application data correctly. |

## Platform boundaries and untrusted data

| Primary source | Use it to check |
| --- | --- |
| [App permissions guidance](https://developer.android.com/training/permissions/usage-notes) | Data minimization, contextual permission requests, and alternatives to privileged access. |
| [android:exported risks](https://developer.android.com/privacy-and-security/risks/android-exported) | Component exposure and version-sensitive defaults. |
| [Improperly exposed directories to FileProvider](https://developer.android.com/privacy-and-security/risks/file-providers) | Narrow file sharing, root-path risks, and grant scope. |
| [Access documents and other files from shared storage](https://developer.android.com/training/data-storage/shared/documents-files) | Provider capabilities, URI grants, unknown sizes, and revoked access. |
| [Zip path traversal](https://developer.android.com/privacy-and-security/risks/zip-path-traversal) | Archive extraction containment and safe destination handling. |
| [WebView native bridges](https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges) | Frame/origin trust, bridge exposure, and unsafe navigation. |
| [Network security configuration](https://developer.android.com/privacy-and-security/security-config) | Trust anchors, cleartext policy, debug overrides, and release network configuration. |

## Release identity and visible disclosure

| Primary source | Use it to check |
| --- | --- |
| [Sign your app](https://developer.android.com/studio/publish/app-signing) | App-signing versus upload keys, distribution channels, updates, and authorized key upgrades. |
| [apksigner](https://developer.android.com/tools/apksigner) | Artifact signature verification, certificate printing, supported schemes, and signing lineage tools. |
| [Secure sensitive activities](https://developer.android.com/security/fraud-prevention/activities) | FLAG_SECURE, capture/display behavior, and its stated limitations. |

## Recheck before making a claim

- Verify the chosen library's current maintenance and deprecation status in its own official documentation.
- Check current Android/target-SDK behavior and actual merged release configuration rather than assuming defaults.
- Recheck relevant backup transports, key-upgrade support, authentication parameters, and hardware/attestation behavior.
- Select current Android MASTG tests; keep requirements, implemented controls, executed tests, and observed results distinct.
- Record the date, version, build, and environment for any time-sensitive conclusion; avoid universal device claims.
