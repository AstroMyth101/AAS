# Firmware Review

## Before reviewing anything
1. Identify the controller, build target, and framework from the actual project configuration. For PlatformIO, check the selected environment.
2. Confirm current branch/commit (`git status`, `git log -1`) and whether the file(s) under review match what's actually checked out.
3. Read the full file(s) under review before commenting — don't review a diff in isolation if surrounding context (state machine, ISR, shared globals) affects safety.

## Target-specific checks

Select the checks relevant to the platform. Apply ESP32 and FreeRTOS examples only when the project uses them.
- **ADC**: calibration applied? attenuation setting appropriate for the expected voltage range? ADC2 pins used while Wi-Fi is active (ADC2 is unusable/contended during Wi-Fi on classic ESP32 — verify against the specific chip variant in this repo, ESP32 vs ESP32-S3 differ here, don't assume).
- **PWM (ledc)**: channel/timer reuse across peripherals? resolution/frequency conflicts if channels share a timer?
- **I2C**: address conflicts on the bus? pull-ups present (external or via config)? bus shared in a way that could block the LCD update?
- **SPI (SD card)**: chip-select pin conflicts with other SPI or GPIO use? safe mount/unmount handling (no writes assumed mid-card-removal)?
- **Wi-Fi + WebSocket telemetry**: blocking calls inside the main loop or a time-critical task? which core/task is telemetry running on relative to control logic? heap fragmentation risk from repeated string/JSON building — check for reused buffers vs. per-loop allocation.
- **ISR safety**: no heap allocation, no blocking calls, minimal work, correct use of `IRAM_ATTR` where required.
- **Memory**: stack size per FreeRTOS task adequate for its worst-case call depth? heap headroom checked, not assumed?
- **Timing**: `delay()`-style blocking vs non-blocking `millis()`/timer-based scheduling — blocking calls in a loop that also services safety-critical control are a real risk, flag them.
- **Power-on/reset state**: Compare the expected reset behavior of each output with the system's documented safe state. Inspect both the wiring and firmware initialization.

## Secrets scan (every review)
Search for hardcoded Wi-Fi SSID/password literals, API keys, tokens, or credentials in source or committed config. If found:
- Flag it explicitly in the summary — don't fix silently unless asked.
- Recommend a gitignored config file or on-device storage (NVS/Preferences) as the fix, but don't implement the fix unasked.

## Confirmed vs. assumed
Every claim about what the code does goes in one of two buckets in the summary. If you're not sure which bucket something belongs in, it's assumed.

## Preparing a cross-check prompt for another AI tool
When the user wants a second AI tool's opinion on the same code, hand off a self-contained prompt, not just a diff:
- The exact file(s)/diff in question.
- The confirmed pin mapping and safety constraints that must not be silently changed (pull from the wiring table / safety review, don't re-derive from scratch).
- An explicit ask, scoped narrowly (e.g. "review this ISR for blocking calls and heap allocation — do not suggest hardware or pin changes not present in the diff").

Treat whatever the other tool returns as an unconfirmed source requiring the same verification discipline as any other AI-generated suggestion — don't merge its output back in without checking it against the actual repo.
