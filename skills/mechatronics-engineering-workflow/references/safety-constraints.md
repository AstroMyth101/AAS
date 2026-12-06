# Control Logic, Calibration & Safety Review

## State machine checklist
- Is every defined state actually reachable, and is every reachable state defined?
- Is there an explicit fault/safe state, and does every error path lead to it?
- Are transitions guarded (can't skip a required calibration or checked state)?
- Is there a timeout/watchdog per state that could otherwise hang (e.g. waiting on a sensor read or Wi-Fi response)?
- How do the outputs respond to a disconnected or failed sensor? Compare the result with the system's required fault response.

## PI/PID checklist
- Anti-windup on the integrator term — is output saturation actually clamped, and is the integrator prevented from accumulating past that clamp?
- Do command limits agree with documented operating limits such as travel, torque, temperature, or pressure, where applicable?
- Is the control loop rate deterministic, or can it be delayed by Wi-Fi/WebSocket/blocking I/O sharing the same task or core?
- Where rapid command changes create a hazard, compare the implemented rate limit with the project's specified limit and units.

## Calibration checklist
- Is calibration data persisted (NVS, SD, etc.) or lost on every reset? If lost on reset, is that intentional and safe, or a gap?
- Are calibration bounds sanity-checked before use (e.g. a flex-sensor reading outside plausible range should be treated as a fault, not used directly)?
- Is there a documented, repeatable calibration procedure, or is it implicit in code that only the original author would know how to run?

## Hardware safety checklist
- Evaluate the physical output circuit and firmware initialization against the required state during power-up, reset, and loss of control.
- Check the supply capacity against the combinations of loads the controller can energize simultaneously.
- Wiring risk: flyback diodes present on relay/solenoid coils? shared grounds correctly implemented? MOSFET gate drive voltage compatible with the logic level actually used (3.3V ESP32 logic vs. gate threshold)?

## What counts as validation — expanded
"Validated" without hardware-in-the-loop access means, specifically:
- A clean compile/build, if the toolchain is available in the current environment.
- A logic desk-check against the checklists above.
- A pin-conflict cross-check against the current wiring table.

It does **not** mean, and must never be phrased to imply:
- Actual sensor readings were observed.
- Actual actuator behavior was observed.
- Timing was measured on-device.

Correctly-worded example: "Desk-checked the state transition logic against the fault-state checklist and cross-checked GPIO34 against the wiring table for conflicts — no hardware run performed."
Overclaim to avoid: "Tested and confirmed the valve responds correctly."

## Removing or relaxing a safety check
Never do this silently. If a requested change requires relaxing or removing a safety check, state the tradeoff explicitly in the summary before making the change, even if the user's request implies they already know.
