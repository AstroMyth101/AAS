# GPIO / Wiring Extraction

## How to extract pin mappings from code
Start with the target's board definitions, device tree, controller I/O map, or pin configuration. For Arduino and ESP-IDF projects, trace relevant declarations and calls such as the following.
- `#define`, `const int`, `constexpr` pin declarations
- `GPIO_NUM_*` (ESP-IDF) and raw integer pin args to `pinMode()`, `digitalWrite()`, `digitalRead()`, `analogRead()`
- `ledcSetup()` / `ledcAttachPin()` (PWM) or ESP-IDF `ledc`/`mcpwm` config structs
- `Wire.begin(sda, scl)` (I2C)
- `SPI.begin(sck, miso, mosi, cs)` and any additional chip-select pins
- `gpio_config_t` structs and `gpio_set_direction()` calls (ESP-IDF)

Label each mapping by its evidence: configured in firmware, documented in a schematic, or verified on the physical assembly. A firmware assignment alone cannot confirm the wiring.

Only record a mapping once you've seen the actual declaration or assignment — a variable name suggesting a function (e.g. `PUMP_PIN`) is a hint, not a confirmation, until you've traced it to where it's actually used.

## Wiring table template

| GPIO | Function | Direction | Component | Signal/Voltage notes | Confirmed source (file:line) | Risk/Notes |
|---|---|---|---|---|---|---|
| | | | | | | |

- **Confirmed source** is mandatory per row — if you can't cite a file:line, the row is unconfirmed; mark it `UNCONFIRMED — needs code/user input` rather than filling it with a best guess.
- **Risk/Notes** is where conflicts, strapping-pin warnings, or input-only-pin warnings go.

## Conflict-checking method
1. Build the complete pin-to-function map first, across the whole file/project — not peripheral-by-peripheral in isolation.
2. Check for pin reuse across peripherals.
3. Check against known ESP32 constraints (verify against the actual chip variant in this repo before applying — ESP32 classic and ESP32-S3 differ):
   - Strapping pins (e.g. GPIO0, 2, 12, 15 on classic ESP32) — using these for arbitrary I/O carries boot-mode risk.
   - Input-only pins (e.g. GPIO34–39 on classic ESP32) — cannot drive an output or use internal pull-up/down.
   - ADC2 contention with Wi-Fi.
4. Anything ambiguous goes in the table as unconfirmed. Never resolve ambiguity by guessing the "likely" intent.
