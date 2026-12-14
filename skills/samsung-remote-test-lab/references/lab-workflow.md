# Official lab references and operating limits

This skill is an original testing workflow. Verify current service behavior before use; articles below have different dates and some describe retired clients.

| Primary source | Use it for | Limit |
| --- | --- | --- |
| [Remote Test Lab](https://developer.samsung.com/remote-test-lab) | Current official entry point and advertised device/service information | Device inventory, availability and reservation conditions can change; inspect the authorized session |
| [Connect to devices using RDB](https://developer.samsung.com/remote-test-lab/blog/en/2022/07/13/connect-to-devices-on-remote-test-lab-using-rdb-in-android-studio) | Official description of the web-client bridge, host helper and ADB connection | Historical guide; do not assume the same menu, helper build or compatibility today |
| [Web-based Remote Test Lab](https://developer.samsung.com/remote-test-lab/blog/en/2021/11/09/test-your-apps-in-multiple-regions-with-the-new-web-based-remote-test-lab) | Application management, logs and the distinction between client experience and device testing | Historical feature descriptions are not proof that every feature is available in a session |
| [Troubleshooting and cleanup](https://developer.samsung.com/sdp/blog/en/2022/08/23/troubleshooting-common-issues-while-using-the-remote-test-lab-service) | Samsung's instruction to remove applications/sensitive data and contact support if cleanup fails | Never rely on an assumed automatic reset; do not change unrelated network settings |
| [Terms of use](https://developer.samsung.com/terms) | Current eligibility, service boundaries and prohibited operations | The owner handles account/terms decisions; this skill grants no authority to accept them |
| [Android Debug Bridge](https://developer.android.com/tools/adb) | Explicit device targeting and available diagnostic/connection commands | Use installed tools and the authorized endpoint; never copy an example endpoint |

## Session plan worksheet

Determine each item before spending the reservation:

- Required model/OS/One UI and whether a substitute can answer only a narrower question.
- Whether the client exposes actual required posture, input, sensor, provider, biometric or network capability.
- Whether the agent host supports the helper and can reach the bridge within its permitted network.
- Whether the app artifact and every test fixture are approved for the lab provider.
- Whether a test build changes application ID, signing, minification, networking, flags or permissions relative to the candidate, and the consequences for claims.
- How to collect evidence privately and how to remove exported files beyond app storage.
- The smallest sequence that tests the unresolved requirement and reserves cleanup time.

If an item cannot be established, record a precise blocker. Prepare test data and instructions offline while waiting for a bounded owner handoff. Do not turn unavailable lab access into a false pass or a reason to impersonate an account owner.

## Evidence limits

A remotely hosted physical device can support claims about the tested app on that configuration. It does not establish all Galaxy models, consumer installation paths, real-world battery life, unexposed peripherals, personal account recovery, or unsupported security states. Use device-side performance evidence and distinguish network streaming artifacts. A skin on an Android emulator is not Samsung firmware evidence.
