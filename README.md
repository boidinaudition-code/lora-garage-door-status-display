# GarageStateClone — LoRa Garage Door Status Display

**A real miniature garage, animated by a wireless closed-door sensor.**<br>
3D-printed shell · XIAO nRF52840 · SX1262 LoRa · servo + lights

<p align="center">
  <img src="assets/media/garage-front.jpg" alt="The owner's completed white miniature garage with black door and removable roof" width="540">
</p>

## In 30 seconds

A magnetic contact at the real garage sends its **closed / not-closed** state over LoRa. A second node inside this miniature moves a small door and lights two LEDs. The miniature is a **decorative status display**, not a controller for the real garage motor and **not a safety device**.

**Only CLOSED is measured.** With one contact, fully open and moving are not measured: OPEN is only an estimate. A broken sensor wire or a door stopped halfway can look NOT CLOSED. **Do not use this as a safety device, obstacle detector, alarm or proof that a door is secure.**

![Architecture: contact to transmitter, LoRa to miniature receiver, no real motor control](assets/diagrams/architecture.svg)

<p align="center">
  <img src="assets/media/garage-demo.gif" alt="Silent demonstration of the miniature opening and closing with its lights" width="360">
</p>

[Silent MP4](assets/media/garage-demo.mp4) · [All eight prototype photos](docs/gallery.md)<br>
The clip shows **miniature motion and lighting**; it does not prove real-garage radio synchronization, RF range or exact wiring.

## What is actually here?

| Included in this repository | Not established by it |
|---|---|
| TX/RX firmware for two **XIAO nRF52840 + Wio-SX1262** header-board nodes | Real-door actuation, measured open position, obstacle sensing |
| One **SAS308** closed contact; raw LoRa status + ACK protocol | Encryption, authentication, replay protection or security certification |
| RX decorative travel: **90° closed → 0° open in 5 s**; **5 s** closing; LEDs | Physically calibrated endpoints or a qualified printed horn/spline |
| RX 8 s watchdog, radio recovery and stale-link indication | Hardware endurance, supply immunity or proven field reliability |
| Parametric CAD for **13 STL / 16 STEP + 4 fit coupons** | Guaranteed component fit, a production PCB or complete TX enclosure |
| Real owner photos and a short silent demonstration | A manufacturing drawing inferred from photographs |

## Build your own: the practical path

You need basic soldering/multimeter skills, a 3D printer and slicer, **two** suitable radio-board kits/antennas, a sensor, servo, low-voltage components and a computer with **Python 3.11**, Git and internet access. This is a hands-on prototype, not a solder-free kit. Read the [licensing scope and third-party exclusions](docs/rights.md) before reuse.

1. **Understand the limits and buy carefully** — [Hardware/BOM](docs/hardware.md), with TX/RX quantities, exact references and unresolved substitutes.
2. **Generate printable files** — [CAD and printing](docs/printing.md#generate-from-a-clean-checkout): public dependencies, all parts and **four coupons**. No private ZIP or paid CAD application is needed for generation.
3. **Dry-fit the mechanism** — [Assembly](docs/assembly.md). Test the genuine servo/LED/USB parts, index the horn **unloaded**, and keep wiring out of the door sweep.
4. **Wire safely** — [Pin-by-pin wiring + SVG diagrams](docs/wiring.md). Meter-test the dry contact, polarity, common ground and USB-C power arrangement.
5. **Build and flash each node** — [Firmware guide](docs/firmware.md). `emetteur` is TX and `recepteur` is RX; both compile from the same source.
6. **Commission only your own authorized hardware** — [Operation, protocol and troubleshooting](docs/operation.md). Digital tests are not RF or physical verification.

### Quick build check (no hardware needed)

```sh
git clone https://github.com/boidinaudition-code/lora-garage-door-status-display.git
cd lora-garage-door-status-display
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python cad/generate_cad.py
python cad/generate_fit_coupons.py
python tools/check_public.py
pio run -e emetteur
pio run -e recepteur
```

Follow the [complete CAD validation sequence](docs/printing.md#generate-from-a-clean-checkout), including mesh/STEP, dimensions, fit coupons and source-consistency checks. First builds download sizeable public CAD/toolchain packages. See that guide for Linux `libGL` prerequisites and output filenames.

**Files:** [CAD source](cad/generate_cad.py) · [Firmware](src/main.cpp) · [Build configuration](platformio.ini) · [CI workflow/artifact instructions](docs/printing.md#files-and-downloads). STL/STEP and compiled binaries are generated, not committed releases. No release download is promised; use local generation or an available successful workflow run's artifacts.

## Power and installation safety

- RX uses **regulated 5 V / at least 2 A**, separate parallel power branches to XIAO and servo, common GND and **470 µF / 16 V** near the servo. **Never power the servo from 3V3 or a GPIO.**
- Check the USB-C breakout's two **5.1 kΩ** CC resistors; actual population and socket fit are not confirmed. The CAD USB aperture is provisional.
- **Disconnect external 5 V and isolate the servo power branch before PC USB programming.** No verified power-path isolation is provided; avoid backfeeding or powering the servo through the computer.
- Do not connect any part to mains, real-door motor controls or safety circuits. Keep sensor fixtures clear of moving hardware and emergency releases.

## Explore the prototype

| Inside the roof | The mechanism |
|---|---|
| ![Radio electronics on the owner's handmade perfboard mount](assets/media/electronics-top.jpg) | ![Servo and miniature door linkage with roof removed](assets/media/servo-mechanism.jpg) |

The photographed perfboard mount is handmade, **not an exact representation of the current generated CAD shelf**. No dimensions or complete wiring are inferred from these photos.

## Troubleshooting, contributions and rights

Start with [symptoms and recovery](docs/operation.md#troubleshooting), [CAD source confidence](docs/printing.md#source-confidence) and [contribution/rights guidance](docs/rights.md). Record actual part variants, measured fit and test results; distinguish numerical checks from hardware evidence.

## License

Copyright (c) 2026 Romain Boidin. **Software: [MIT](LICENSE). Design, documentation and owner media: [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0).** CAD Python scripts in `cad/` are design sources under CC BY-SA 4.0, not MIT; the owner's generated STL/STEP parts use the same design license. Suggested credit: “GarageStateClone by Romain Boidin”.

**Four third-party supplier models are excluded from both licenses**; their redistribution rights remain undocumented. Dependencies retain their own licenses. See [Licensing](docs/rights.md), [NOTICE](NOTICE.md) and the [reference manifest](cad/vendor_models/manifest.json) for exact scope and exclusions.
