# Build, flash and calibrate the firmware

[Wiring](wiring.md) · [Operation/protocol](operation.md) · [CAD setup](printing.md#generate-from-a-clean-checkout)

## Build without hardware

Use CPython **3.11** and the pinned [requirements](../requirements.txt). From a clean checkout:

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
pio run -e emetteur
pio run -e recepteur
```

PlatformIO environments retain their existing identifiers: **`emetteur` = transmitter (TX)**, **`recepteur` = receiver (RX)**. Both use `xiaoble_adafruit`, the Arduino Adafruit nRF52 core and **RadioLib 7.1.2**. The [configuration](../platformio.ini) pins the public nordicnrf52 platform Git commit. PlatformIO downloads additional toolchain/framework packages on first build; internet access and disk space are required. The core supplies `Servo.h`: do **not** add the separate Arduino Servo library, whose nRF52 port is incompatible here.

Outputs are `.pio/build/emetteur/firmware.*` and `.pio/build/recepteur/firmware.*`. A successful workflow can provide a `garage-state-clone-firmware-compile` artifact on its run page (30-day retention); there is no promised release download or OTA updater. A build proves compilation, **not flashing, RF operation or physical travel**.

## Flash only the intended USB board

These commands are instructions for a builder with permission to operate their own hardware, not tests run by this guide. Identify the board and USB port yourself. **Unplug external 5 V and disconnect/isolate the servo power branch before connecting PC USB**, so PC VBUS cannot power the servo or conflict with external power. Leave the horn unloaded for first powered checks.

```sh
pio device list
pio run -e emetteur -t upload
# Connect the receiver instead, then:
pio run -e recepteur -t upload
pio device monitor -b 115200
```

Upload protocol is `nrfutil`. If needed, double-press board reset for the bootloader, then inspect the newly enumerated port; select the actual port using `--upload-port` rather than guessing. Disconnect the first node when flashing the other. Fit both antennas before running radio firmware; obey local radio rules. There are no motor-control commands.

## Calibration and configuration

Source of truth is [src/main.cpp](../src/main.cpp), with compile-time role selection in [platformio.ini](../platformio.ini). No SSID, IP, cloud token or personal configuration is required.

| Setting | Default / meaning |
|---|---|
| `OPEN_SENSOR_PRESENT` | `0`; one contact on TX D6, D7 unused |
| `SINGLE_SENSOR_OPEN_ESTIMATE_MS` | `40000UL`; decorative estimate only, not open-position detection |
| `ANGLE_CLOSED` / `ANGLE_OPEN` | **90° / 0° servo command** |
| `OPEN_TRAVEL_MS` / `CLOSE_TRAVEL_MS` | **5000 / 5000**; proportional duration for partial reversal |
| `RADIO_MHZ` and other radio constants | Must match on both nodes; local compliance required |

**Index the horn without load** using the [assembly sequence](assembly.md#2-index-the-horn-without-load). A changed endpoint can damage the mechanism if the linkage binds. Measure your linkage and keep firmware/code constants and documents consistent if you modify them. The firmware does not measure servo position, current or an obstacle. Its single-contact default cannot reliably distinguish fully open from stuck midway, disconnected sensor or any other NOT CLOSED condition.

Both nodes use packed eight-byte raw LoRa messages with no authentication/encryption. RX recovery includes an **8 s watchdog**, **80 s silence** reinitialization, **30 s recovery spacing**, **5 s radio-error retry**, **150 s stale** indication. This does not apply to TX's fatal initialization loop; see [protocol and recovery](operation.md).
