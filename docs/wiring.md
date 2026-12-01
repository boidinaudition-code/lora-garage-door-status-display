# Wiring and power

[Hardware](hardware.md) · [Assembly](assembly.md) · [Firmware](firmware.md)

These are **electrical netlists**, not physical connector layouts. Disconnect every power source before soldering. Inspect the actual header-board variant and measure continuity. GPIO logic is **3.3 V, not 5 V tolerant**. No connection to the real motor, mains or safety circuit is part of this design.

## Shared radio connections

Both nodes use the same XIAO nRF52840 and Wio-SX1262 header stack. Sources: [Seeed header-board schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf), [XIAO pinout](https://wiki.seeedstudio.com/XIAO_BLE/), and [firmware constants](../src/main.cpp).

| XIAO label | nRF52840 pin | Function on both nodes |
|---|---|---|
| D1 | P0.03 | SX1262 DIO1 interrupt |
| D2 | P0.28 | SX1262 RESET |
| D3 | P0.29 | SX1262 BUSY |
| D4 | P0.04 | SX1262 NSS / chip select |
| D5 | P0.05 | RF switch enable, HIGH; radio DIO2 controls switch |
| D8 | P1.13 | SPI SCK |
| D9 | P1.14 | SPI MISO |
| D10 | P1.15 | SPI MOSI |
| 3V3 / GND | — | Wio stack supply / common logic ground |

The Wio button shares **D0 (P0.02)** and connects it to ground, with a 10 kΩ pull-up to 3V3. D6/D7 are accessed at **XIAO pads**; they are not routed to the radio by the Wio board. Do not assume ESP32-S3 B2B wiring is compatible. Fit suitable **868 MHz antennas before any transmission**.

## Transmitter

![Transmitter electrical netlist](../assets/diagrams/transmitter.svg)

| From | To | Detail |
|---|---|---|
| Isolated 5 V USB supply | TX XIAO USB-C | Independent from receiver supply |
| D6 (P1.11) | SAS308 wire 1 | `INPUT_PULLUP`; no external voltage |
| GND | SAS308 wire 2 | Dry contact only |
| D7 (P1.12) | Not connected | Default single-sensor build |
| Wio antenna connector | Appropriate antenna | Check actual connector/type |

With the magnet at CLOSED, the contact must close and D6 reads LOW. With magnet removed, D6 reads HIGH. Test the switch off-board with a meter. There is no polarity on the dry contact, but there **is** polarity on power connections. Protect extension joints against moisture and add strain relief without obstructing the door.

## Receiver

![Receiver electrical netlist](../assets/diagrams/receiver.svg)

| From | To | Detail |
|---|---|---|
| USB-C breakout VBUS | Insulated 5 V bus | Regulated 5 V only |
| Breakout GND | Common ground bus | All RX circuit grounds below |
| 5 V bus | XIAO 5V/VBUS | Separate branch, not servo current through board |
| Ground bus | XIAO GND | Logic reference |
| 5 V bus / GND | Servo supply + / − | Direct power branch; verify wire colors |
| D6 (P1.11) | Servo signal | 3.3 V command only |
| 5 V bus / GND | 470 µF capacitor + / − | Near servo; negative stripe to GND |
| 5 V bus | 330 Ω → white LED anode | Series current limitation |
| White LED cathode | BC547B collector C | Low-side switching |
| BC547B emitter E | GND | Check actual manufacturer pin order |
| D7 (P1.12) | 4.7 kΩ → BC547B base B | HIGH turns white light on |
| BC547B base B | 100 kΩ → GND | Off-state pull-down |
| XIAO 3V3 | 680 Ω → orange LED anode | Low-current indicator |
| Orange LED cathode | D0 (P0.02) | LOW lights LED; INPUT/high impedance turns off |

**Never configure D0 OUTPUT HIGH** in this circuit: its shared button can short it to ground. Pressing the Wio button can light the orange LED independently of firmware. Do not wire the orange indicator as a conventional active-HIGH output. Do not drive the white LED directly from D7 or omit resistors. Verify current/brightness with the actual LEDs; the WCS101 assortment does not establish the supplied GTG502WWC drawing's electrical ratings.

## Power and USB-C

- Use **one regulated 5 V / at least 2 A supply** for RX, split into parallel branches **before** XIAO and servo. A capacitor helps transients but does not cure an undersized supply.
- **Never power the servo from 3V3 or a GPIO.** All RX grounds must join. TX and RX have no inter-node wire.
- Inspect Gotronic **49067** before use. USB-C requires **separate 5.1 kΩ Rd resistors from CC1 to GND and CC2 to GND** if not already populated. Do not short CC1/CC2 or duplicate existing Rd. Seller connector voltage ratings do not authorize more than 5 V; this is not a PD negotiation circuit.
- The 49067 board is published as 21 × 15 × 4.5 mm; socket-face offsets, plug clearance and CC population are **unverified**. The CAD rear **10 × 4.2 mm aperture is provisional**, not a proven connector cutout.
- **Remove external 5 V and disconnect/isolate the servo power branch before programming via a PC.** XIAO 5V is VBUS: a computer must not backfeed the distribution bus or become the servo's power path. Never join two supplies' positive outputs without a verified isolation/power-path design. No such isolation is provided here.
- Two SC02 terminals may be fitted to separate cut perfboard. The photographed distribution board is handmade; there is no qualified PCB layout or CAD bracket for it.

## Unpowered inspection checklist

1. Verify header orientation, continuity of every net and no short between 5 V/3V3/GND.
2. Verify capacitor and LED polarities; check transistor **C/B/E**, not just TO-92 appearance.
3. Confirm resistances (330 Ω, 680 Ω, 4.7 kΩ, 100 kΩ; conditional two 5.1 kΩ Rd).
4. Check dry-contact continuity with magnet near/far; protect joints and insulate exposed copper.
5. Keep servo power disconnected during initial USB programming; index the horn **unloaded** using the [assembly sequence](assembly.md).
6. Before loaded integration, measure 5 V and 3.3 V and check actual current on a protected bench. Radio/hardware commissioning is a builder action, **not validated by compile or CAD tests**.
