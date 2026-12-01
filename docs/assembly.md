# Assembly: measure, dry-fit, then connect

[Hardware](hardware.md) · [Printing](printing.md) · [Wiring](wiring.md) · [Prototype gallery](gallery.md)

The photos document the owner's working miniature, not a manufacturing specification. In particular, the **handmade perfboard/distribution mount in the photos is not the generated CAD shelf or a supplied PCB design**. Do not derive dimensions, fastener references or a complete netlist from photographs. The supplied CAD remains a fit-test prototype.

## 1. Print and inspect the mechanical interfaces

Print the [four fit coupons](printing.md#fit-coupons) in your final material first. Check the hinge pin/bore, screw pilot and servo-ear pitch with the actual hardware. Keep power disconnected. Assemble base, shell, left bearing and door without force; sweep the **physical door from vertical 0° to horizontal 90°** by hand. This physical angle convention differs from the servo command (90° closed, 0° open).

The left hinge pin is printed on the door. Dry-fit the bearing before a small compatible adhesive joint; no metal axle or bearing screw is specified. The cradle has **four** base fixing points and **two** separate servo-ear pilots. Measure screw length and head diameter; keep screws clear of moving parts and wires. Do not assume M2×8 or the supplied ear screws fit without trial.

## 2. Index the horn without load

1. Leave the horn **off the shaft** and the door mechanically disconnected. Inspect the servo, supplied central screw and linkage.
2. Flash the boards with **external power removed and servo power disconnected** (see [firmware](firmware.md)). Reconnect only the intended verified bench power arrangement afterward.
3. Before any powered commissioning, install antennas and verify legal RF use. With no door load, establish the CLOSED command **90°** using the switch/status setup. Do not rotate or force the powered shaft by hand.
4. Remove power, index the horn for a vertical closed door, then verify open command **0°** unloaded, with no collision at either endpoint. Firmware uses **5 s** full travel each way; change endpoints only after measuring your particular linkage.
5. Only after unloaded travel, horn retention and clearances are proven, couple the door and test gently. Stop immediately for binding, excessive current, buzzing or heating. Never use torque to drive through a printed stop.

The printed `15_palonnier_rond_D10_hub_D4_P3` is a **prototype**, not a validated splined servo accessory. Its socket is smooth Ø4 × 3 mm: it has **no modeled spline**, no proven torque retention and provisional screw clearance. A smooth socket may slip or require a measured insert/spline design. The door-side Ø12 disk remains blank: no guessed bolt pattern is supplied. Validate the central screw and torque transfer before attaching flat faces. **Never glue onto the servo shaft.** Do not treat successful STL generation as proof that this coupling works.

## 3. Install electronics without damaging them

- Fit the removable attic shelf, then the actual XIAO/Wio stack. Two **PETG** side clips retain the lower Wio board; four support pads and two tie slots remain as fallback. Never force clips against SMD components, antenna coax or connectors. Validate actual board outlines, solder protrusions, insulation, roof clearance and repeated insertion fatigue.
- The white LED goes **from below** into holder 09 (Ø6.5 flange cavity, Ø4.4 lead exit), pointing into the garage. It uses two Ø2 pegs in Ø2.6 shelf holes. Check the real LED against the GTG502WWC reference, not a presumed WCS101 identity.
- Insert the orange LED from the rear of its left-front holder, under the bearing, behind the small Ø2 optical hole. Test flange/body fit and polarity. A small electronics-compatible neutral-cure silicone spot near the flange can retain LEDs after dry-fit; do not coat the lens or use corrosive cure products.
- Route servo wires through the **four** right-wall clips, outside the door sweep. Run thin insulated wires straight up the rear channel and insert its **removable cover from above** with the roof off. Do not glue the cover; useful depth is only about 2 mm. Bulky connectors do not belong inside it.
- Trial-fit the 49067 breakout and chosen USB plug before fixing the base. The **10 × 4.2 mm opening is provisional**. Two strap tunnels are provided; no exact screw-hole pattern is claimed. Provide your own insulated perfboard mounting and strain relief.

## 4. Finish the facade and roof

The black mailbox and pedestrian door are static cosmetic inserts. Keep two visible **5 mm** gaps: garage opening→mailbox and mailbox→pedestrian door. The pedestrian panel is **17 mm** wide; its five grooves/handle do not make it an operable door. Glue only after dry-fit; handle the tiny white mailbox rectangle carefully. The **intercom is removed**, with no part or pocket. The roof includes nine standing-seam ribs and fascia ribs, two side flashings and a front drip edge; do not glue the removable roof shut.

## 5. Wiring and checks before installation

Complete the [pin-by-pin wiring and power checklist](wiring.md). Meter-test the dry contact, polarity, CC resistors and supply rails. Only CLOSED is confirmed; magnet removed must never be treated as measured OPEN. Provide a protective TX enclosure and robust sensor/magnet mounts yourself. Keep all fixtures clear of springs, tracks, rollers and emergency release paths; do not alter real-door controls or safety devices. This display does not control the real motor.

Radio commissioning, physical fit, load endurance and installation safety remain **builder verification**, not results supplied by this repository. See [operation and recovery checks](operation.md#builder-commissioning-checklist-not-execution-evidence).
