---
name: samsung-remote-test-lab
description: Prepare and conduct bounded Android compatibility testing on real Samsung devices through Samsung Remote Test Lab and its supported Remote Debug Bridge. Use when planning remote Galaxy qualification, connecting an already authorized lab session, collecting physical-device evidence, or cleaning up a shared test device.
---

# Samsung Remote Test Lab

## Establish access and scope before using the lab

1. Read [current official entry points and limitations](references/lab-workflow.md). Verify current availability, service conditions, client requirements, host support, and reservation constraints. Historical articles explain capabilities; do not copy their ports, device inventories, pricing, or client versions as current facts.
2. Identify the exact requirement that needs real Galaxy hardware, model/OS/One UI targets, APK hash and signer, synthetic fixture, test cases, session budget, evidence destination, and cleanup owner. Prepare a runnable plan before reserving scarce time.
3. Use only an authorized bounded connector or owner-provided session through a supported client/RDB channel. Do not sign into the owner's account, use their credentials/cookies, operate their account session, accept new terms, or change account settings. If setup requires the owner, specify the reservation and limited handoff needed; continue offline preparation.
4. Treat APK upload as disclosure to Samsung-operated infrastructure. Verify the build and data are authorized for that destination. An owner-only artifact location is not itself permission to upload its contents to a third party.
5. Use synthetic records, an approved test build, and approved test services. Never upload signing keys, secrets, production credentials, personal financial backups, or private user evidence. Do not sign into personal Google, Samsung, cloud, or banking accounts on a shared lab device.
6. Verify host network reachability and RDB/ADB capability without bypassing sandbox, firewall, service, or account controls. If unsupported or blocked, report the exact missing prerequisite. A skill cannot provide a reservation, connector, credentials, or hardware by itself.

## Prepare before the session

- Validate the artifact, application ID/version/variant and signing-certificate digest. Select a build that can be removed cleanly without disturbing another installation.
- Prepare a short ordered plan: install/launch, critical visible workflow, provider boundary, lifecycle transition, relevant adaptive UI, evidence export, cleanup. Allocate time for cleanup before the session ends.
- Prefer local/emulator testing for already-answerable logic. Reserve physical time for One UI, OEM/provider, hardware or configuration differences. Do not repeat a whole host suite on a lab device without a concrete purpose.
- Prepare scripts only against the authorized application, target, and test-owned files. Use stable UI selectors and bounded waits. Do not blindly replay gestures from a different layout or OS.
- Keep connection addresses, authorization prompts, session metadata and raw serials private; use neutral evidence labels such as `lab-phone-01` in reports.

## Connect and prove the environment

1. Have the owner or an approved bounded service establish the reservation and enable the supported RDB session. Read the live client instructions; never invent a connection endpoint or use an unrelated port from an example.
2. Obtain the RDB client only through Samsung's current official instructions. Validate its origin and host compatibility before running it. Do not assume an agent container can run a desktop client or reach the local bridge.
3. Use the authorized endpoint and verify the expected device. Scope every ADB command to that device. Confirm any required debugging consent through the permitted handoff; never silently authorize access to a different device.
4. Record exact model, Android/API, One UI where available, build, ABI, page size, window and relevant settings from live evidence. Record the session as **remote physical Samsung hardware**; do not imply local possession or full environmental equivalence.
5. Confirm installation and launched package identity against the candidate. If another application or unexpected signer conflicts, investigate or select an approved clean test target; do not wipe or overwrite unrelated data.

## Run and collect bounded evidence

Execute the prepared cases against the installed artifact. Check visible outcomes and durable state, not just internal test hooks. Mark each case `PASS`, `FAIL`, `PARTIAL`, `BLOCKED`, `NOT_RUN`, or `NOT_APPLICABLE` with an explicit reason.

Prioritize applicable checks:

- Samsung picker/provider behavior, content URI access, import/export cancellation, inaccessible files and recovery using synthetic data.
- Window resizing, split-screen, orientation, keyboard/system-bar insets and navigation; verify DeX or fold posture only when actually supported and exposed in the session.
- Accessibility, increased font/display size, light/dark mode, focus/input alternatives, and touch reachability within the available interface.
- App resume, process recreation and repeated actions with no duplicate or lost committed state. Distinguish mechanisms and document test controls.
- Relevant performance measurements using device-side tooling. Remote stream latency and streamed frame rate are not direct app responsiveness measurements.

Do not enable a screen lock, enroll biometrics, add accounts, root the device, flash firmware, change device management or disable protections to force a pass. Mark unavailable authentication, sensors, radio, peripheral, network or security scenarios blocked and route them to suitable authorized hardware. A lab substitute model does not qualify the exact required model.

Capture only required logs/screenshots/traces and sanitize before external sharing. An inability to capture a protected screen is not an app failure by itself; inspect declared behavior through an authorized method. Keep screenshots of the owner's account or booking UI out of artifacts.

## Clean up and verify completion

1. Before expiry, remove only the test-owned application, synthetic data, exported files, clipboard content and temporary session changes using the permitted tools. Do not run broad storage deletion or a factory reset.
2. Verify removal of the package and test-owned residual files; clearing app data alone does not prove exported files were removed. Record cleanup evidence without exposing personal paths or connection details.
3. Disconnect the specific RDB/ADB session and release the reservation through the approved channel. Do not stop unrelated ADB servers or sessions.
4. If the session expires or cleanup fails, report cleanup as unverified. Give the owner the minimal device/session reference needed for Samsung support through a private channel; do not independently contact support without authorization. Never assume the service reset the device.
5. Deliver [a session report](assets/session-report.md) with real Markdown evidence links, exact tested configuration, artifact identity, case results, limits, remaining blockers, and cleanup status.

Use `samsung-compatibility` for OEM-specific cases and `android-qa` for acceptance traceability when available; keep this procedure usable without either dependency. Use the existing task's reporting and orchestration rules. Do not launch a new engineering operation, consume unapproved sessions, or equate physical access with certification. Preserve exact scope: remote lab evidence complements local device and release testing.
