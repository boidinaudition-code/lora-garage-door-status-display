# LoRa Garage Door Status Display

**A 3D-printed miniature garage that follows a wireless door sensor, with a moving door and lights.**

<p align="center">
  <img src="assets/media/garage-demo.gif" alt="The real miniature opening and closing with white and orange lights" width="360">
</p>

[Watch the silent MP4](assets/media/garage-demo.mp4) · [Prototype photos](docs/gallery.md)

A magnetic contact at the real garage sends its state over LoRa to the miniature. **Only CLOSED is measured; OPEN is estimated.** A door stopped halfway or a broken sensor wire can look NOT CLOSED. This is a decorative display, **not a safety device**, alarm, obstacle detector or controller for the real motor.

The clip shows the built miniature's motion and lighting, not a radio-range or real-door synchronization test.

## Build your own

You need basic soldering and multimeter skills, a 3D printer/slicer and a computer. The main hardware is **two XIAO nRF52840 + Wio-SX1262 header-board kits with antennas**, one **SAS308** contact, a **DMS-MG90** servo, two LEDs and a regulated **5 V / at least 2 A** receiver supply. This is a hands-on prototype, not a solder-free kit.

1. **Get the hardware** — [Bill of materials](docs/hardware.md), with TX/RX quantities, supplier references and checks before buying substitutes.
2. **Get the printable parts** — [Download STL/STEP and four fit coupons](docs/printing.md#files-and-downloads) from a successful Actions run (GitHub sign-in required, 30-day retention), or [generate locally](docs/printing.md#generate-from-a-clean-checkout) with Python 3.11. No paid CAD application or private ZIP is needed.
3. **Print and dry-fit** — [Printing guide](docs/printing.md#fit-coupons), then [assembly](docs/assembly.md). Test the actual components and index the servo horn **unloaded** before coupling the door; the printed horn is not a validated spline.
4. **Wire the two nodes** — [Pin-by-pin wiring, diagrams and power checks](docs/wiring.md). Never power the servo from 3V3 or a GPIO, or connect this circuit to mains, real-door controls or safety circuits.
5. **Build and flash** — [Firmware guide](docs/firmware.md). `emetteur` is TX; `recepteur` is RX. **Remove external 5 V and isolate servo power before PC USB programming** to prevent backfeeding.
6. **Commission and troubleshoot** — [Display states and bench checks](docs/operation.md), or jump to [symptoms and recovery](docs/operation.md#troubleshooting). Fit antennas before radio use and follow local RF rules. Physical fit, servo endpoints, power stability and radio range need checking on your hardware.

## How it works

![Contact to transmitter, LoRa to miniature receiver, no real motor control](assets/diagrams/architecture.svg)

The receiver moves its decorative door between **90° closed and 0° open**, taking **5 s** each way, and signals motion or a stale link with its lights. Raw LoRa status/ACK messages have **no authentication, encryption or replay protection**; do not rely on them for security. See [operation and protocol](docs/operation.md) for states, timing and recovery.

## Sources and reuse

[CAD sources](cad/README.md) · [Firmware source](src/main.cpp) · [Build configuration](platformio.ini) · [Validation workflow](.github/workflows/cad-validation.yml)

Copyright (c) 2026 Romain Boidin. **Software: [MIT](LICENSE). Owner's design, CAD Python, documentation and media: [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0).** Four third-party supplier models are excluded from both licenses; their redistribution rights remain undocumented. See [licensing, attribution and contributions](docs/rights.md) and [NOTICE](NOTICE.md) before reuse, especially for reference-containing STEP exports.
