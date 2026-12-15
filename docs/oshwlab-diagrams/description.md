# DotGlow V1: ESP32-S3 USB-C speaker board for an LED matrix clock

*(text for the OSHWLab project page; the four diagrams in this folder go with it)*

## 1. Overview and videos

DotGlow V1 is a 128 x 31.1 mm two-layer PCB that stacks on the back of a MAX7219 4-in-1 LED matrix module (32 x 8 pixels). It replaces the ESP32 dev board and the jumper wires of the DotGlow WiFi + Bluetooth LED matrix clock. The board is **built and working**: display, WiFi time, Bluetooth app control, alarms, countdown timer, stopwatch, speaker sounds and firmware updates.

- Functional demonstration video: https://youtu.be/t2kReQhPZXg
- Principle explanation video: [add link]
- Web flasher (install the firmware from the browser): https://electroiot.github.io/DotGlow-ESP32/

## 2. Performance parameters

| Item | Value |
|---|---|
| Board | 128 x 31.1 mm, 2 layers, fits the back of a 4-in-1 MAX7219 module |
| Controller | ESP32-S3-WROOM-1-N16R8: WiFi 2.4 GHz, Bluetooth LE, native USB, 16 MB flash, 8 MB PSRAM |
| Supply | 5 V from USB-C (or a 5 V adapter input). Full display brightness can draw about 1 A: use 5 V / 1 A or better |
| Logic | XC6220 3.3 V regulator (1 A); 74AHCT125 shifts the display signals to 5 V |
| Display | 32 x 8 pixels with 4 modules; 4 to 16 modules chained (up to 8 x 128); 16 brightness levels; night mode and light sensor |
| Audio | MAX98357A I2S class-D amplifier, 8 ohm speaker; 10 alarm and timer sounds |
| Time functions | NTP time with time zones; 6 alarms (days, snooze); countdown timer from 1 second to 99 hours; stopwatch with button |
| Wireless | Android app over Bluetooth LE with Secure Connections; 6-digit PIN shown on the display; web page on the clock's IP address |
| Updates | From GitHub over WiFi (automatic or on request), from the app over Bluetooth (about a minute), or a new board over USB from the phone or the web flasher |
| Safety | After repeated crashes the clock starts in safe mode (WiFi and updates only), so a bad update can always be replaced |
| Test status | V1 built and working. Power draw and update times above are design values, not yet measured |

## 3. Block diagram and power

![block diagram](1-block-diagram.png)

![power tree](2-power-tree.png)

## 4. Key circuits and how they work

- **Power:** USB-C (5 V only, CC resistors 5.1 k) or the optional adapter input join through two SS34 diodes into one +5 V rail. That rail feeds the display and the amplifier directly. An XC6220B331 regulator makes 3.3 V for the ESP32-S3 and the logic. A USBLC6 chip protects the USB data lines.
- **Display interface:** the MAX7219 needs a logic high of at least 3.5 V when it runs from 5 V. The ESP32-S3 outputs 3.3 V, so a 74AHCT125 buffer lifts DIN, CS and CLK to a clean 5 V before the 5-pin header (VCC, GND, DIN, CS, CLK).
- **Audio:** the ESP32-S3 sends I2S (BCLK, LRC, DIN) to a MAX98357A. Its output is bridge-tied, so neither speaker wire is ground. GPIO15 pulls the SD pin low to mute it. Sounds are synthesised in firmware, so no audio files are needed.
- **Programming:** hold BOOT and tap RESET, then flash over the native USB port. USB data goes from the connector straight to GPIO19 / GPIO20.
- **Inputs:** BOOT, RESET and a stopwatch button; connectors for a light sensor (LDR), an NTC, a DHT22 and an I2C device (a clock chip is planned for V2).

## 5. Firmware and app: flowcharts

![firmware flow](3-firmware-flow.png)

![pairing and update](4-pairing-and-update.png)

The same commands serve the web page and the Bluetooth app, so every feature works from both.

## 6. Materials and downloads

- Firmware, hardware files and documentation: https://github.com/ElectroIoT/DotGlow-ESP32
  - Schematic PDF, PCB PDF, Gerber, BOM: `hardware/pcb/easyeda/` and `hardware/pcb/bom/`
  - Pin map of the ESP32-S3 module: `hardware/pcb/ESP32-S3-WROOM-1-PINOUT.md`
  - 3D-printable cases (experimental): `hardware/enclosure/`
  - Bluetooth and web protocol: `docs/PROTOCOL.md`; firmware structure: `docs/ARCHITECTURE.md`
- Android app (Google Play): https://play.google.com/store/apps/details?id=com.electroiot.dotglow
- App source code: https://github.com/ElectroIoT/DotGlow-Android
- Web flasher: https://electroiot.github.io/DotGlow-ESP32/
- Licence: CERN-OHL-P-2.0 (hardware), MIT (software)

## 7. Known issues and Rev2

V1 has two small fit issues: the mounting holes are 22.5 mm apart in height (the display module has 20 mm), and the 5-pin display header is about 1 mm off. Rev2 fixes both (holes 20 mm, header centred, 470 uF capacitors instead of 100 uF). Rev2 is updated in EasyEDA and not built yet.

Made by ElectroIoT.in
