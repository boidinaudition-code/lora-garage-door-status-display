# Hardware and bill of materials

[Overview](../README.md) · [Wiring](wiring.md) · [Assembly](assembly.md)

## Two nodes, one measured position

The **transmitter (TX)** sits near the real door and reads a single magnetic dry contact. The **receiver (RX)** drives only the miniature. Use two Seeed **XIAO nRF52840 + Wio-SX1262** header-board kits (SKU **102010710**), not ESP32 boards or the SX1262 B2B variant. The boards in the prototype photos are XIAO nRF52840. The radio firmware is custom point-to-point LoRa, **not Meshtastic or LoRaWAN**.

| Item | TX | RX | Specification / recorded supplier reference |
|---|---:|---:|---|
| XIAO nRF52840 + Wio-SX1262 | 1 | 1 | Two 7-pin headers; [Seeed kit](https://wiki.seeedstudio.com/xiao_nrf52840%26_wio_SX1262_kit_for_meshtastic/) |
| Suitable 868 MHz antenna | 1 | 1 | Correct connector and local frequency band; fit before transmission |
| SAS308 contact + magnet | 1 set | — | [Gotronic 26449](https://www.gotronic.fr/art-contact-magnetique-miniature-sas308-12751.htm) |
| DMS-MG90 positional servo | — | 1 | DFRobot SER0039 / [Gotronic 36923](https://www.gotronic.fr/art-servomoteur-dms-mg90-32266.htm), inspect supplied horn/screws |
| Polarized capacitor | — | 1 | 470 µF / 16 V, [04947](https://www.gotronic.fr/art-condensateur-radial-470uf-16v-3386.htm) |
| BC547B NPN transistor | — | 1 | [02173](https://www.gotronic.fr/art-transistor-bc547b-1336.htm); verify C/B/E for actual manufacturer |
| 330 Ω / 680 Ω / 4.7 kΩ / 100 kΩ | — | 1 each | 0.5 W axial; [04130](https://www.gotronic.fr/art-5-resistances-1-2w-330-8486-2653.htm), [04134](https://www.gotronic.fr/art-5-resistances-1-2w-680-8486-2657.htm), [04144](https://www.gotronic.fr/art-5-resistances-1-2w-4-7-k-8486-2667.htm), [04160](https://www.gotronic.fr/art-5-resistances-1-2w-100-k-8486-2681.htm) |
| Warm-white indicator LED | — | 1 | Originally WCS101 assortment / [03989](https://www.gotronic.fr/art-assortiment-de-130-leds-wcs101-39775.htm); see identity caveat below |
| Orange indicator LED | — | 1 | L7113NC 5 mm / [03051](https://www.gotronic.fr/art-led-5-mm-l7113nc-2086.htm), not a self-flashing LED |
| USB-C 5 V breakout | — | 1 | [Gotronic 49067](https://www.gotronic.fr/art-platine-a-connecteur-usb-type-c-2-0-31137.htm), not a PD trigger |
| Two-way terminal | — | 2 | SC02/2.54 / [48930](https://www.gotronic.fr/art-bornier-sc02-2-54-15468.htm), on separate perfboard |
| 5.1 kΩ USB-C Rd resistor | — | 0 or 2 | Only if absent from breakout; [15944](https://www.gotronic.fr/art-5-resistances-1-2w-5-1-k-8486-8829.htm) |
| Insulated power distribution/perfboard | — | As needed | [BCS050 12470](https://www.gotronic.fr/art-plaque-d-essais-bcs050-6931.htm), cut and insulated; no modeled bracket |
| Regulated isolated USB supply | 1 | 1 | TX USB 5 V; RX **5 V / at least 2 A**, verified for actual servo load |
| USB data cable / power cables | As needed | As needed | Correct connector, current rating and strain relief |

Also provide insulated flexible wire, two conductors for any sensor extension, solder/heatshrink, suitable fasteners, nonconductive TX enclosure, sensor/magnet fixtures, filament, printer/slicer, soldering tools and multimeter. These are **not all supplied as printable designs**.

### Before buying substitutes

A generic **dry-contact** magnetic switch can be electrically suitable only after continuity testing; it is not a verified mechanical replacement for SAS308. A positional servo, transistor, antenna, USB breakout or LED with a similar name is **not a drop-in substitute**: check pinout, logic level, supply/current, connector, body/shaft/ear dimensions and clearances. Continuous-rotation servos and power LEDs are not equivalent. No alternative part has been physically qualified here.

SAS308 is catalogued as 24 × 15 × 6 mm with a 250 mm molded cable and a maximum 15 mm magnet gap. Treat that gap as a limit, not a mounting target. Confirm **magnet present → contact closed** using a meter, regardless of NO/NC wording. A broken wire looks like NOT CLOSED; there is no supervised loop or open-position measurement.

### Fasteners and unfinished interfaces

The servo cradle has **four** base fixing positions, separate from the **two** servo-ear screws. M2×8 is a trial candidate for the base, not a guaranteed length/head fit. Ear notches are nominally Ø2 mm at **29 mm** pitch; measure supplied screws and test the coupon. No default M3 inserts, metal hinge pin, tall PCB spacers or roof screws are needed. The left hinge pin is printed with the door. Do not buy a second sensor for the default build.

Optional purchase leads, **not a mandatory cart**: [screws/nuts/washers](https://www.gotronic.fr/cat-visserie-685.htm) (11636 / 11592 / 11593), [trial self-tappers 11850](https://www.gotronic.fr/art-10-vis-auto-taraudeuses-2-2x6-5mm-6681.htm), [ties 11845](https://www.gotronic.fr/cat-colliers-de-serrage-1330.htm), [fixed cable clips 49463](https://www.gotronic.fr/art-12-clips-support-de-cable-40452.htm), [JR adapter 37783](https://www.gotronic.fr/art-adaptateur-pour-servos-vers-contacts-males-35364.htm), [signal wire 49090](https://www.gotronic.fr/cat-fil-de-cablage-souple-0-14-mm-1569.htm), [heatshrink 08906](https://www.gotronic.fr/cat-gaine-thermoretractable-823.htm). No listed screw has a certified fit in printed plastic.

### Dimensions are not interchangeable evidence

The supplied GTG502WWC warm-white drawing specifies Ø5 body, Ø5.9 flange, 8.6 mm head, 2.54 mm lead pitch and 29 ± 0.5 mm leads. **It does not establish that the WCS101 assortment LED is GTG502WWC.** Check the LED actually bought against its holder. The CAD uses that drawing as a conditional reference, not a part identification. Similarly, the generic MG90-A STEP is not the exact DMS-MG90 drawing. See [CAD/source confidence](printing.md#source-confidence).

## Cost and structured purchasing data

The retained [hardware data](../cad/hardware_bom_v5.json) contains **historical package prices from 22 November 2026**: core electronics EUR **23.43**, including a complete LED assortment and resistor packs; SAS308 EUR **3.90**. Those are not current quotes or the complete build cost. Radio kits, power supplies, cables, fasteners, tools, filament and shipping are outside that subtotal. USB-C extras are also separate. Current availability/pricing is not checked; consult supplier pages. The [dimension catalogue](../cad/component_dimensions_sources_v7.json) preserves sources, unknowns and confidence levels.

## Safety gate

Use regulated **5 V only**. Never connect GPIOs to mains, the garage motor, relay outputs or safety circuits. Keep fixtures clear of springs, tracks, rollers and emergency release mechanisms. This is a decorative status display, **not an alarm, obstacle detector or safety device**. Read the complete [power and wiring checks](wiring.md#power-and-usb-c) before applying power.
