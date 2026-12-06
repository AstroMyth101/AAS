# Arduino → ESP-IDF Migration Planning

## Principle
Incremental, one subsystem at a time. Never propose or execute a full-project conversion in one jump unless the user explicitly asks for exactly that, in those terms.

## Suggested order
1. **Build system skeleton** — add `CMakeLists.txt`/`sdkconfig` alongside the existing `.ino`/`platformio.ini` without deleting the working Arduino build. Get it compiling as a skeleton before migrating any logic into it.
2. **One leaf peripheral driver at a time**, lowest-risk first — e.g. I2C LCD or SD-card logging before anything touching actuators or the control loop.
3. **Control/state-machine logic last**, only after the peripheral drivers it depends on are proven working under ESP-IDF.
4. Keep a running mapping doc of Arduino API → ESP-IDF equivalent actually used in this migration (don't pre-fill it with the general API — only what's actually been migrated so far), e.g.:
   - `pinMode()`/`digitalWrite()` → `gpio_config()`/`gpio_set_level()`
   - `analogRead()` → `adc_oneshot` driver (API differs between ESP32 and ESP32-S3 — verify against the chip actually in use)
   - `ledcSetup()`/`ledcAttachPin()` → `ledc` driver or `mcpwm`
   - `Wire` → `i2c` driver
   - `SPI` → `spi_master`
   - Arduino `loop()` → one or more FreeRTOS tasks (note the priority/stack-size choice explicitly, don't default silently)

## Things that differ and must be verified, not assumed
- Check the watchdog configuration for each build, including which tasks it monitors and the timeout used.
- Default task priorities and stack sizes.
- ADC calibration API differs between ESP32 and ESP32-S3 — confirm the chip variant before reusing calibration code across them.

## Hard rule
Never migrate safety-critical control code in the same step as a build-system or unrelated-peripheral change. Each migration step should be reviewable and revertable on its own.
