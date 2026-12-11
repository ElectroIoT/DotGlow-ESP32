# Changelog

## 0.4.7 (2026-12-11)
- Update check: while it retries after a failed try it now shows "Checking GitHub (try n)" instead of the old error.
  If a check needed retries but worked, the result tells how many tries and what the network said on the first failure.

## 0.4.6 (2026-12-11)
- Update check and install: more tries (5 and 4). When it still fails, the message adds what the network says (name
  found or not, plain TCP connection ok or failed, WiFi strength), to find out why it sometimes fails.

## 0.4.5 (2026-12-11)
- Fix: "Could not reach GitHub (connection refused)" when checking for updates. The check now reads the newest version
  from one short connection to github.com (it used to need two more connections for version.txt), and tries up to
  three times; installing also tries up to three times.

## 0.4.4 (2026-12-11)
- A failed update check now says why (certificate, memory...) and how much memory was free, instead of only
  "connection refused".
- Also an update test release: nothing else changes on the clock.

## 0.4.3 (2026-12-10)
- Update test release: no change in what the clock does. It lets you check that a clock on 0.4.2 finds and installs
  the update by itself, and that the app shows the new version.

## 0.4.2 (2026-12-09)
- Stopwatch goes back to the clock by itself after it stops: 30 seconds by default (was 30 minutes, fixed). The new
  setting `swExit` (10 s, 30 s, 1 min, 5 min, 30 min, never) is in the app under Stopwatch.
- Web flashers show a picture of the DotGlow V1 board.

## 0.4.1 (2026-11-28)

### Fixed
- Bluetooth replies longer than 512 bytes were lost, so the app could not load the settings of a 0.4.0 clock
  (and of older clocks with long messages or many special days).
- The web API answers `stopwatch`, `timer`, `alarm`, `alarm/set`, `alarm/del` and `sound`.

## 0.4.0 (2026-11-26)
- Speaker support (MAX98357A I2S amplifier; DotGlow V1 board: GPIO 5 / 6 / 7 / 15): 10 synthesised sounds, volume.
- Alarms: up to 6, weekdays or once, own sound each, snooze, gets louder, `alarm/set`, `alarm/del`, `alarm` ops.
- Countdown timer with its own end sound, `timer` op; stopwatch start / pause / reset sounds in 4 styles.
- While ringing, the stopwatch button or BOOT: tap = snooze, hold = stop.
- Test builds run API ops typed on the USB serial port.
- First GitHub release: clocks can now update themselves over WiFi.
- Web flasher also on GitHub Pages: https://electroiot.github.io/DotGlow-ESP32/
- Web flasher at https://mtpcode.com/flash/ (ESP Web Tools; ESP32, ESP32-S3, ESP8266). `tools/make_web_flasher.py`
  publishes each release's images + manifests to the website repo.
- Desktop flasher (`desktop-flasher/`): window + command line for PC. Detects the chip, downloads the latest firmware
  from the same catalog the app uses (MD5-checked), full install or update that keeps settings. Tested on an ESP32-S3.
- Hardware: 6-module "plus" case set: loose light shield (a grid with one cell per LED), name plate ("ElectroIoT.in")
  engraved in the base, DHT22 sensor pocket (mounting only; the firmware cannot read it yet). Options `shield`,
  `nameplate` / `plate_text`, `dht22` in `dotglow_case.scad`; set in `hardware/enclosure/stl/6-modules-plus`.
- Hardware: 3D-printed case "Lean" in `hardware/enclosure` (OpenSCAD, parametric): leaning face, smoked acrylic
  front, floating pedestal, removable back plate (screws or snap) with a DC jack, optional USB-C slot, 12x12 button
  and LDR. STLs + preview images.

## 0.3.1 (2026-10-03)
- BOOT button double press rotates the display 180° (upside down) and back; the app has a matching switch.
- Docs: power from a 5 V / 1 A (or stronger) charger, not a computer USB port (dim / stuck / garbled display and
  restarts were all power); flash-pin warning for the ESP32 DevKit; `tools/display-test` for wiring checks.

## 0.3.0 (2026-10-02)
- Stopwatch: `stopwatch` op, stopwatch screen (MM:SS / HH:MM, tenths bar, blinking when paused), optional push
  button on GPIO4 (S3) / GPIO13 (ESP32).

## 0.2.0 (2026-10-02)
- Firmware updates over Bluetooth (`ota/begin`, OTA characteristic, `ota/end`), progress bar on the display.
  Writes without response + a 7.5-15 ms connection interval: 1.2 MB in about 26 s.
- INFO reports the release asset and Bluetooth-update support.
- Links that never get encrypted are dropped after 60 s (a phone could get locked out by one).
- The clock keeps advertising while connected, so a reopened app always gets back in.
- `tools/release.py`: app images, full images for USB flashing, `firmware.json` for the app.
- ESP32-S3 builds use a 4 MB flash header (run on every S3 module).

## 0.1.0 (2026-10-02)
- ESP32 / ESP32-S3 port of the ESP8266 Matrix Clock: web dashboard, WiFi setup hotspot, animations, night mode,
  light sensor, messages, special days, login, 4-16 modules, GitHub updates, safe mode.
- Bluetooth LE service with PIN pairing (shown on the display) and the shared command layer (`api.cpp`).
