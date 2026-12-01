# Operation, protocol and troubleshooting

[Overview](../README.md) · [Firmware](firmware.md) · [Wiring](wiring.md)

## What the display means

Only CLOSED is measured by the SAS308. Absence of the magnet means **NOT CLOSED**, not moving or fully open. After 40 seconds without the magnet, TX estimates OPEN (plus debounce/processing delay). The real door could be stopped midway or the sensor wire broken. RX opens the miniature immediately on NOT CLOSED; it does not wait for that estimate.

| Received status / condition | Miniature | White light | Orange light |
|---|---|---|---|
| CLOSED (0), at rest | Servo command 90° | Off | Off |
| MIDDLE / NOT CLOSED (2), or estimated OPEN (1) | Opens toward command 0° | On only after miniature reaches open command | 2 Hz during miniature movement, steady afterward |
| SENSOR_FAULT (3) | No new target; existing motion can finish | Off | 5 Hz unless stale |
| No valid status, radio error, or ≥150 s since last status | Last target retained; motion may finish | Off | Two short flashes every 2 s |

Full travel takes **5 s in either direction**, proportionally shorter when reversing partway. Repeated same-target packets, including MIDDLE→OPEN, do not restart motion. Servo command angles are not measured angles. Servo attaches on the first valid non-fault status, initially assuming CLOSED; it remains attached at rest. The two-contact fault state is supported by code but is not normally produced by the single-sensor default.

## Radio configuration

| Parameter | Value in both nodes |
|---|---|
| Modulation | Raw point-to-point LoRa, not LoRaWAN |
| Frequency | 868.125 MHz |
| Bandwidth / spreading factor | 125 kHz / SF8 |
| Coding rate | 4/5 (`RadioLib` parameter 5) |
| Transmit power | +10 dBm |
| Sync word / preamble | 0x12 / 8 symbols |
| TCXO | 1.8 V |
| Network / protocol | 0x6A93 / version 1 |

Use a suitable antenna on **each** node and comply with local band, power and duty-cycle rules. Firmware does not enforce a duty-cycle budget. Do not simply increase power or repeat traffic continuously to fix range problems.

### Eight-byte wire format

The packed structure is sent directly on the nRF52840 (little-endian 16-bit fields):

| Offset | Bytes | Field |
|---|---:|---|
| 0 | 2 | Network 0x6A93 |
| 2 | 1 | Version 1 |
| 3 | 1 | Kind: STATUS 0x53 or ACK 0x41 |
| 4 | 2 | Sequence counter |
| 6 | 1 | State: CLOSED=0, OPEN=1, MIDDLE=2, SENSOR_FAULT=3 |
| 7 | 1 | Reserved, transmitted as zero (not validated on receive) |

TX debounces for **150 ms**, reports at startup/on change and sends a **60 s heartbeat**. A report has up to **three attempts**, **600 ms ACK wait**, **250 ms retry pause**. Retries reuse the sequence. RX delays its ACK by **50 ms**, copying sequence/value; TX matches sequence and frame type/network/version. Failed reporting does not cause a continuous retry loop; a later change or heartbeat reports again.

**No encryption, authentication or replay protection.** There is no authentication of either node. The network ID is only a filter; LoRa CRC detects accidental transmission errors, not an attacker. RX accepts repeated sequences. Anyone with compatible radio settings could spoof a status/ACK. Do not use this display for security decisions or unattended actuation.

## Receiver recovery

- **8 s nRF52840 hardware watchdog**, fed only after a completed RX loop; can reset a blocked CPU loop.
- Reconfigure/rearm SX1262 after **80 s silence**; recovery attempts are at least **30 s apart**. Before any first status, silence is measured from the last initialization attempt, so no-status startup attempts repeat after 80 s.
- Explicit radio failure is retried after **5 s**. DIO1 level is checked as well as a remembered interrupt edge. RX is rearmed after packets.
- At **150 s** without valid status, the link is stale; recovery does not erase the last commanded door target.
- USB diagnostics are optional: DTR and buffer space are checked; messages may be dropped instead of blocking the display.
- These measures do not fix brownouts, broken wiring, missing antennas or physical binding. **TX still halts on fatal radio initialization failure**; RX recovery must not be generalized to TX. There is no persistent crash log or periodic MCU reboot.

## Troubleshooting

| Symptom | Inspect first |
|---|---|
| Build cannot find Servo / wrong nRF52 API | Use the pinned platform and bundled Adafruit-core Servo; do not install Arduino's separate Servo library |
| Board not found for upload | Data-capable USB cable; external power/servo disconnected; double-press reset for bootloader; inspect actual port |
| Radio initialization error | Exact header variant, D1..D5/SPI wiring, 3.3 V supply, antenna, same radio settings; TX may require reset after correction |
| Orange double flashes | No fresh status or radio error; inspect both nodes, supply and antenna; 150 s stale is not a physical door state |
| Miniature opens while real door is midway | Expected single-contact limitation, not measured OPEN |
| White LED dark | It is off while moving/stale/fault; inspect polarity, resistor, BC547 pinout and shared ground |
| Orange lights on button press | D0 is shared with the Wio button; expected electrical behavior |
| Reset on movement / hot servo | Stop power; check binding, polarity, supply current, voltage drop and capacitor; do not bypass watchdog |
| CAD import / count errors | Use a fresh checkout, generate garage and coupons; no stale STEP overrides; see [CAD guide](printing.md) |
| Roof/USB/LED/horn does not fit | Digital geometry is not physical qualification; measure real components and print coupons before changing geometry |

## Builder commissioning checklist (not execution evidence)

When authorized and legal to operate the hardware: test on a protected bench with antenna installed, servo unloaded, meter-verified switch/wiring, and no connection to the real motor. Verify CLOSED/NOT CLOSED display, safe travel endpoints and current draw. Check loss of TX for over 150 s, recovery when TX returns, and cold boot. Observe RX for 30–60 minutes and overnight under normal conditions; record reset reasons, supply voltage and observed failures. Do not claim a soak test, RF range or real-garage synchronization merely because firmware compiles or this checklist exists.
