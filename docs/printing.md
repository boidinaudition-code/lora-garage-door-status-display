# CAD, printing and source confidence

[Overview](../README.md) · [Assembly](assembly.md) · [Rights](rights.md)

## Files and downloads

**To print without installing CAD tools:**

1. Open [Actions: Build and validate CAD, firmware and public docs](https://github.com/boidinaudition-code/lora-garage-door-status-display/actions/workflows/cad-validation.yml).
2. Select a successful **main** run for the source revision you want. On its summary page, scroll to **Artifacts**.
3. Sign in to GitHub and download **`garage-state-clone-cad-step-stl`**. Extract the ZIP: `stl/` contains the parts, `coupons/` the fit tests and `step/` editable geometry. Do not print the reference assemblies.

Artifacts expire after **30 days** and are not releases. If none is available, [generate the same files locally](#generate-from-a-clean-checkout). Check the run's revision and successful checks as well as the extracted file counts; an artifact's existence alone is not validation. Reference-containing STEP exports have [unresolved third-party redistribution rights](rights.md#third-party-geometry--excluded).

Expect **13 STL**, **16 STEP**, and **4 coupons**. The three extra STEP files are the full reference assembly, structure-only assembly and simplified XIAO. Exact basenames:

- `GarageStateClone_V2_assemblage_STEP_references.step`
- `GarageStateClone_V2_STRUCTURE_SANS_REFERENCES_ONSHAPE.step`
- `REF_XIAO_NRF52840_SIMPLIFIE_POUR_ONSHAPE.step`

The `V2` and French names are stable file identifiers, not instructions to build an older design. All outputs come from the selected source revision.

| STL basename (without `.stl`) | Function / starting print orientation |
|---|---|
| `01_coque_blanche` | Shell; base down, inspect supports for internal features |
| `02_socle_noir` | Base; flat underside down |
| `03_toit_noir_pente` | Removable roof; inspect underside/skirt supports and visible seam finish |
| `04_porte_noire` | Moving rigid door; broad face down only after checking hinge/disk supports |
| `05_palier_gauche` | Left bearing; orient to preserve bore and flange |
| `06_support_servo_step_0p3mm_PROTOTYPE` | Servo cradle; choose orientation for ear pilots and gusset strength |
| `07_faux_plafond_combles_XIAO` | Attic shelf; plate down, **PETG** for two flexible clips |
| `09_support_led_blanche` | White LED holder; keep flange cavity and peg detail clear |
| `10_boite_aux_lettres_noire` | Black mailbox insert; broad face on bed |
| `11_couvercle_goulotte_arriere` | Removable rear wire-channel cover; broad flat face down |
| `12_porte_pietonne_noire` | Static pedestrian facade insert; back down |
| `14_insert_blanc_boite_lettres` | Tiny white mailbox stripe; broad face down |
| `15_palonnier_rond_D10_hub_D4_P3` | Prototype servo horn; STL is already transformed flat to Z0 |

**Verify exact names against generated outputs**; the [generator](../cad/generate_cad.py) is authoritative. Most STL retain assembly coordinates, not bed-oriented coordinates. There is intentionally no part 08 or 13. Slice parts separately; do not print the reference assembly as one fused object. No certified slicer profile is supplied. PLA can be used for rigid trials; PETG is recommended for flexible retention. Start with conservative layers/walls appropriate to your printer, inspect supports and print coupons before complete parts. The tiny 0.8 mm-high stripe is delicate. Printing tolerances, material creep and strength remain unqualified.

## Generate from a clean checkout

Use **CPython 3.11**, a virtual environment and the pinned [requirements](../requirements.txt). On Debian/Ubuntu, install Python 3.11 with its venv support and `libgl1` if your runtime lacks `libGL.so.1`. CAD needs CadQuery 2.8.0 and trimesh 4.11.1; numpy and OpenCascade bindings are installed transitively. No proprietary CAD program, owner ZIP or printer-specific software is required to generate files. Other OS/Python combinations have not been verified here.

```sh
git clone https://github.com/boidinaudition-code/lora-garage-door-status-display.git
cd lora-garage-door-status-display
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python cad/generate_cad.py
python cad/generate_fit_coupons.py
python tools/check_public.py
python -m unittest discover -s tools -p 'test_*.py'
python cad/qa_geometry.py
python cad/verify_gotronic.py
python cad/test_step_exports.py
python cad/test_hardware_bom.py
python cad/test_component_dimensions_sources.py
python cad/test_fit_coupons.py
python cad/test_repo_consistency.py
```

Run from the repository root. Generation writes ignored files under `cad/stl`, `cad/step`, `cad/coupons` and two runtime JSON reports. Prefer a **fresh checkout**: the generator does not delete obsolete exports. Optional local `cad/refs/*.step` files override the committed BREP; leave them absent for the documented reproducible path. The archive importer is only for owners of matching original archives, not a prerequisite.

## Fit coupons

`python cad/generate_fit_coupons.py` writes four independent test meshes:

- A: hinge bores **3.6 / 3.8 / 4.0 mm** against the printed pin.
- B: screw pilots **1.6 / 1.7 / 1.8 mm** with the actual fastener.
- C: **Ø12 blank horn datum**. Dots are visual marks, not a validated drilling pattern.
- D: DMS-MG90 **29 mm ear pitch**, Ø1.7 pilots, checked against genuine servo ears/screws.

Use the intended material, orientation and process. A successful coupon does not prove a loaded assembly. Do not drill the horn disk using an invented spline or bolt pattern.

## Current dimensions and interfaces

All dimensions below are **design values in mm**, not measurements inferred from photos. X points left→right, Y facade→rear, Z up. Shell width/depth is **105.6 × 85**, not the complete outer envelope including roof overhangs. Nominal structural wall is **2.4**; base/roof **3**. Shallow facade pockets leave locally thinner material.

| Feature | Current design |
|---|---|
| Roof top front / rear | **62 / 78**; nine standing seams on top and front fascia, two side flashings and front drip edge |
| Door / opening | **55 × 41.4 × 2.4** / **55.6 × 42**; nominal **0.30 per face** |
| Side piers / hinge | **11 / 39**; printed pin Ø3.2, bore Ø3.8; bearing 4.6 × 12 × 12 |
| Servo ears / base | Two Ø1.7 ear pilots, **29 mm** pitch, four separate base fixings (Ø2.3 clearance); two gussets and 5 mm cable notch |
| Door disk / horn | Door blank Ø12; horn disk Ø10 × 2.2, hub Ø7, smooth Ø4 socket 3 deep, total 5.2; provisional Ø2.2 screw passage / Ø4.5 counterbore |
| Attic shelf | **100.2 × 25 × 2.4**, Y55..80 / Z46; four board pads, **2 clips** and two backup tie slots |
| Cable retention | **4 clips**, no lower wire eyes; rear straight 7.2-wide channel, **cover** 7.9 × 1.1 × 27.8, nominal 0.20 edge clearance |
| White LED reference | GTG502WWC body Ø5 / flange **Ø5.9**, head 8.6, lead pitch **2.54**, leads **29 ± 0.5**; lower Ø6.5 holder cavity, upper Ø4.4 lead exit |
| Orange LED reference | Body Ø5 / flange Ø5.9; recessed **left** under bearing, center X5.3/Z32; Ø2 optical hole |
| USB-C | 49067 breakout; **10 × 4.2 provisional** rear opening, actual plug/socket placement unmeasured |
| Cosmetic facade | Opening→**5 mm**→black mailbox **7 × 7**→**5 mm**→**17 mm** pedestrian door→5 mm shell edge |

The pedestrian panel is 17 × 37.8 × 0.76 in a 17.6 × 38.4 pocket, five grooves and handle, **fixed decorative**. The mailbox has a separate **white rectangle** 5.1 × 0.8 × 0.35. **Intercom removed**: no pocket or printable component. Cosmetic roof ribs and proportions are design interpretation, not measurements of a real building.

Servo drawing datums: official DMS-MG90 oriented XYZ **30 / 12 / 33**, case length23, shaft **6 mm** from case end (11 from ear-span end), ears at **29 mm**, ear underside **16.00 mm** from base. Generic MG90-A STEP oriented XYZ **32.5 / 12.221 / 33.4** is not identical. Ear support includes 0.30 clearance; visual estimates of ear thickness/upper offsets do not drive tight fits. Screw heads/lengths and torque coupling remain unknown. Door-disk face to shaft-tip gap is **2.2**, different from the **3.0** shaft-to-panel-edge datum.

## Source confidence

- **Executable geometry**: [generator](../cad/generate_cad.py), [dimension data](../cad/bom_dimensions_v1.json), [source catalogue](../cad/component_dimensions_sources_v7.json). Legacy schema/version suffixes are stable identifiers, not a release history to follow.
- **Published documentation**: [DMS-MG90 drawing](https://www.gotronic.fr/pj2-dimensions-dms-mg90-36923-2320.pdf), [XIAO specifications](https://wiki.seeedstudio.com/XIAO_BLE/), [Wio schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf), [BC547 family datasheet](https://www.onsemi.com/pdf/datasheet/bc546-d.pdf). Verify actual transistor manufacturer pinout.
- **Identified but not decoded**: Seeed [XIAO DXF archive](https://files.seeedstudio.com/wiki/XIAO-BLE/XIAO-nRF52840-DXF.zip) and [bottom-pad archive](https://files.seeedstudio.com/wiki/XIAO-BLE/Bottom-pad-positioning.zip). No precision footprint or mounting-hole claim is derived from them.
- **Owner-supplied drawings** (23 November 2026): servo dimension sheet, orange LED drawing, `Warm white LED.pdf` for **GTG502WWC**, SC02 terminal screenshot. Attachments are not provided as public downloads. GTG502WWC is **not confirmed identical to WCS101**. SC02 two-contact width5.48, depth6.5, housing8.5, pin projection3.5 and pitch2.54 are reference drawing values; distribution mounting is unmodeled.
- **Owner-supplied horn dimensions** (27 November 2026): smooth Ø4 bore ×3 depth. Splines, torque retention and actual fastener fit **not verified**.
- **Licensing**: the owner's CAD Python design sources, geometry data and generated STL/STEP parts use **CC BY-SA 4.0**, not MIT. The **four third-party geometry models are excluded from both MIT and CC BY-SA 4.0**: redistribution rights remain undocumented, including copies embedded in assembly STEP exports. Archive/member hashes are preserved in the [manifest](../cad/vendor_models/manifest.json); provenance is not a license. Keep references separate from printables. See [Licensing](rights.md).

## CAD checks versus physical checks

Tests validate source/data consistency, BREP integrity, mesh volume/watertightness, STEP roundtrips and sampled collision clearances. The door sweep is sampled at **5° increments**, not mathematically continuous proof. They do **not** certify printed fit, strength, fatigue, antenna/cable/connector clearance, electrical safety, servo calibration, RF range or real-door synchronization.

The detailed XIAO BREP has 77 solids; simplified export uses one analytical envelope preserving the bounding box, **not** pins/holes/components. If Onshape reports import faults, try the simplified/structure-only STEP in a new import. A Git update does not update an existing Onshape document. CadQuery success is not Onshape certification; see [Onshape import help](https://cad.onshape.com/help/Content/Document/importing_files.htm). Four reference models contain multiple solids (servo2/XIAO77/Wio39/transistor1); they are not printable parts.
