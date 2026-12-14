---
name: android-security
description: "Assess, implement, and verify Android application security within an authorized scope. Use for threat modeling, least privilege, storage encryption and Android Keystore lifecycle, backup/export exposure, APK signing continuity, malicious imports, content URIs, exported components, WebView bridges, network trust, sensitive screenshots, and diagnostic leakage, with evidence mapped to relevant OWASP MASVS and MASTG controls."
---

# Android Security

Tie each security claim to a threat, an implemented control, and observed evidence.
Execute within the existing task plan and authorization; do not infer permission to test unrelated applications or services.
Use synthetic data. Read [primary sources](references/primary-sources.md) for current platform behavior and applicable OWASP tests.

## 1. Establish scope and threat model

1. Identify the supplied source revision or artifact, package, variant, build type, SDK levels, and dependency versions.
2. Inspect the actual stack, including Compose/Views, native libraries, WebViews, cross-platform plugins, and server boundaries.
3. Review the merged release manifest and packaged configuration; debug source settings may differ from the shipped artifact.
4. List sensitive assets, entry points, trust boundaries, retention, and every destination where data can leave the app.
5. Select relevant attacker capabilities: an untrusted app or document provider, network observer, device holder, or compromised process.
6. State device-lock, hardware, backend, and operating-system assumptions; distinguish assumptions from verified controls.
7. Map applicable requirements to current MASVS controls and Android MASTG tests, recording scope and test status.

Cover storage, caches, journals, backups, exports, network requests, IPC, display surfaces, and diagnostics in the data-flow inventory.
Do not claim complete MASVS compliance from a subset of checks or treat every resilience feature as mandatory for every app.

## 2. Minimize access and validate boundaries

- Justify each permission and request it at the relevant action; handle denial and later revocation without bypasses.
- Inspect exported activities, services, receivers, and providers; expose only required entry points with appropriate caller authorization.
- Validate deep links and intent payloads before privileged work. A hidden screen or intent filter is not an authorization check.
- Treat content URIs as opaque capabilities; use ContentResolver and accept only the schemes and operations required by the feature.
- Narrow FileProvider paths and grants; avoid broad root mappings and unnecessary write or persistent grants.
- Treat provider metadata, filenames, MIME claims, returned streams, and nested URIs as untrusted even after a user selects a document.
- For WebViews, inspect redirects, frames, navigation allowlists, JavaScript/native bridges, file access, and message origin validation.
- Use normal TLS certificate and hostname validation. Keep debugging trust overrides confined to debug builds; reject trust-all fixes.
- Review embedded SDKs, native code, dynamic loading, and release dependency provenance where they affect the threat model.
- Treat obfuscation, root detection, and integrity signals as supporting controls with bypass limits, not substitutes for authorization.

## 3. Design encryption and recovery together

- Identify the exact bytes requiring protection and the adversary encryption is intended to resist.
- Distinguish app sandbox access, device encryption, and application-level encryption; one does not prove the others.
- Check the current status of the chosen cryptographic API or maintained library before adding it; avoid custom cryptographic designs.
- Use authenticated encryption with correct nonce/IV handling, versioned formats, and explicit integrity failure behavior.
- Keep cryptographic key material out of source, resources, logs, exported files, and diagnostic bundles.
- Use Android Keystore when its key protection and authorization properties meet the requirement; inspect the parameters actually used.
- Define authentication timing, permitted authenticators, lock-state behavior, and biometric-enrollment invalidation deliberately.
- Handle authentication cancellation, transient unavailability, permanently invalidated keys, missing aliases, and corrupted ciphertext distinctly.
- Plan recovery for restore to another device, reinstall, credential changes, and lost keys before promising recoverable encrypted data.
- Never silently replace a missing key, fall back to plaintext, or erase unreadable records merely to make an error disappear.
- Verify hardware backing for the actual key and device. Use validated attestation when the threat model requires a remote trust decision.
- Exercise lock or enrollment changes only in an authorized disposable test environment; do not alter a user's live credentials for an audit.

## 4. Establish actual encrypted-storage evidence

1. Write distinctive synthetic sensitive values through the app path under review, then flush/close and restart as appropriate.
2. Identify every resulting store: database, write-ahead log/journal, preferences, cache, temporary files, exports, and available backup artifacts.
3. Inspect those artifacts with authorized access; record the mechanism and scope. Failure to access the sandbox is a limitation, not proof of encryption.
4. Verify the configured encryption path is the path actually used, with successful authorized recovery and rejection of wrong keys or tampered data.
5. Test auth cancellation, key loss/invalidation, and restoration according to the design; confirm no plaintext fallback or unintended data deletion.
6. Check that rejected data never reaches a committed store or a displayed trusted result; include integrity of metadata where relevant.

A binary file, an encryption dependency, an “encrypted” class name, or absence of a plaintext string is insufficient alone.
Support the claim with implementation/configuration review, runtime artifacts, and negative tests; bound it to the inspected stores and build.
Do not claim to have proven cryptographic strength by running a few functional tests.

## 5. Review backups and deliberate exports

- Inspect the release manifest, backup rules, and data-extraction rules applicable to the OS and target SDK.
- Evaluate cloud backup and device-transfer paths separately, plus other supported transfer modes when applicable.
- Do not assume one allowBackup setting establishes exclusion on every device or transport.
- Check whether restored ciphertext can obtain its original key or an authorized recovery key; non-exportable keys cannot simply be copied with app files.
- Exclude secrets or define an explicit recoverable backup design; verify behavior with a supported test method where available.
- Make plaintext versus encrypted export a deliberate product decision; scope recipients, temporary files, grants, and cleanup accordingly.
- Test cancellation and provider failure; a half-written export or expired grant must not be reported as a completed safe transfer.

## 6. Verify signing continuity without changing identity

1. Obtain the expected signing-certificate SHA-256 digest from an independently trusted prior release or authorized release record.
2. Inspect the actual APK using apksigner verify --verbose --print-certs; record artifact hash, package/version, supported signing schemes, and observed digest.
3. Compare expected and observed identities for the correct distribution channel. Distinguish debug, upload, and app-signing certificates.
4. Account for an approved signing lineage or key upgrade where relevant; validate the intended update path on supported Android versions.
5. If the expected identity is unavailable, label continuity BLOCKED even if signature verification succeeds.

Never define “expected” by copying the certificate from the same untrusted artifact being checked.
Do not regenerate, rotate, replace, or export signing keys as a routine build fix, and do not uninstall an existing app to conceal a signature mismatch.
Treat a key change as a separate authorized migration with channel, update, recovery, and compatibility consequences.
Keep private keys and keystore passwords out of commands that expose them in logs or process listings.

## 7. Test hostile input without damaging live data

- Bound input bytes, expanded archive size, per-entry size, entry count, nesting, and processing time; enforce limits during streaming.
- Reject traversal, absolute paths, unsafe links, duplicate/colliding destinations, and writes outside a private staging directory.
- Verify canonical containment using directory boundaries, not a naive string prefix; avoid extraction into a directory another actor can modify.
- Validate schemas, types, required fields, relationships, duplicates, and unsupported versions before committing imported data.
- Test malformed, truncated, oversized, reordered, and repeated synthetic inputs; inspect the unchanged live-data invariant after rejection.
- Exercise hostile or unavailable providers, permission loss, cancellation, and process interruption, including cleanup and retry behavior.
- Check exported entry points with the caller capabilities in the threat model; record exactly which component and operation were exercised.

## 8. Inspect visible and diagnostic disclosure

- Apply screenshot and recording restrictions only where the threat model calls for them; verify all relevant windows, dialogs, and surfaces.
- Check recent-task previews, notifications, clipboard/autofill behavior, logs, crash reports, analytics, and support exports for sensitive data.
- Keep release debugging and diagnostic access intentional; inspect the actual release settings and SDK behavior.
- Collect only necessary evidence, with synthetic values or redaction; exclude secrets and unrelated personal or project information.
- Treat FLAG_SECURE as a limited display control; it does not establish storage encryption or prevent every capture or overlay threat.

## Evidence and reporting

Use **PASS**, **FAIL**, **PARTIAL**, **BLOCKED**, **NOT_RUN**, or **NOT_APPLICABLE** for each check.
PASS means the stated expectation was observed; FAIL means it was violated; BLOCKED means a prerequisite was missing; NOT_RUN means it was not executed. Use PARTIAL for explicitly incomplete coverage and NOT_APPLICABLE only with a scope-based reason.
Record the build, environment, method, expected result, observed result, and evidence location without unnecessary device/account identifiers.
Separate source review from runtime observation and keep remaining assumptions visible.

| Finding or control | Threat / relevant control | Status and evidence | Remediation or remaining limit |
| --- | --- | --- | --- |
| Synthetic import rejects traversal without writes | Untrusted archive / applicable MASVS control | PASS / FAIL / PARTIAL / BLOCKED / NOT_RUN / NOT_APPLICABLE; artifact and method | Untested format or unresolved path |

Do not present emulator behavior, Play Protect results, screenshots, build success, app self-report, or a valid signature as proof that an app is secure.
Limit hardware, biometric, backup-transport, and manufacturer claims to verified environments; state precisely what remains untested.
Prioritize reproducible impact and practical fixes; retest affected controls without expanding into unrelated systems.
