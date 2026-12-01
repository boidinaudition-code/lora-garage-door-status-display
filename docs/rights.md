# Licensing

Copyright (c) 2026 Romain Boidin. This repository uses **MIT** for software and **CC BY-SA 4.0** for the owner's hardware design, documentation and media. These are separate scopes, not a choice of either license for every file. The root MIT text does not relicense the CC material or third-party models.

## License scope

| Directory / files | License |
|---|---|
| `src/` (firmware), `platformio.ini` | [MIT](../LICENSE) |
| `tools/` (scripts and tests), `.github/` (CI), `requirements.txt`, repository configuration (`.gitattributes`, `.editorconfig`, `.gitignore`), Python scripts outside `cad/` | [MIT](../LICENSE) |
| `cad/*.py`, including `generate_cad.py`, `generate_fit_coupons.py`, import/QA/verification scripts and tests | [CC BY-SA 4.0](../LICENSE-CC-BY-SA-4.0) |
| Owner-authored geometry and dimension data in `cad/`, including design metadata in `cad/vendor_models/manifest.json` | [CC BY-SA 4.0](../LICENSE-CC-BY-SA-4.0); third-party provenance is not a license grant |
| Generated owner-designed STL/STEP parts, fit coupons and structure-only exports | [CC BY-SA 4.0](../LICENSE-CC-BY-SA-4.0); third-party geometry remains excluded |
| `README.md`, `docs/`, Markdown documentation in `cad/`, `NOTICE.md` | [CC BY-SA 4.0](../LICENSE-CC-BY-SA-4.0) |
| `assets/diagrams/` (including wiring SVGs), owner's photos/video/GIF in `assets/media/` | [CC BY-SA 4.0](../LICENSE-CC-BY-SA-4.0) |
| The four third-party models listed below, their decoded STEP/BREP and copies in assembly exports | **Excluded from both project licenses**; redistribution rights undocumented |
| Third-party dependencies and tools | Their respective licenses; neither project license overrides them |

**CAD Python is an explicit exception to the software MIT scope:** the scripts in `cad/` are the source of the hardware design and are licensed under CC BY-SA 4.0, not MIT. The owner's generated parts and adaptations of that design remain subject to CC BY-SA's attribution and ShareAlike terms when shared. Running a generator does not grant rights to the third-party references it loads.

The full [CC BY-SA 4.0 legalcode](../LICENSE-CC-BY-SA-4.0) is an unmodified copy downloaded from [Creative Commons](https://creativecommons.org/licenses/by-sa/4.0/legalcode.txt). See also the root [license and exclusion notice](../NOTICE.md).

## Attribution and reuse

For CC BY-SA material, a suggested credit is **“LoRa Garage Door Status Display by Romain Boidin”**, with a link to [this project](https://github.com/boidinaudition-code/lora-garage-door-status-display), the copyright notice, a link to [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and an indication of changes. Retain supplied attribution, license and warranty notices. Share adaptations under CC BY-SA 4.0 or a license allowed by its ShareAlike clause; do not imply endorsement. For example:

> LoRa Garage Door Status Display by Romain Boidin — Copyright (c) 2026 Romain Boidin. CC BY-SA 4.0. Source: https://github.com/boidinaudition-code/lora-garage-door-status-display. License: https://creativecommons.org/licenses/by-sa/4.0/. Changes: describe your modifications here. Provided as-is, without warranty.

For MIT software, retain the copyright and permission notice in copies or substantial portions as required by [LICENSE](../LICENSE). The suggested CC credit is not an extra MIT condition.

## Third-party geometry — excluded

These four retained supplier models remain the property of their respective authors. **They are excluded from both MIT and CC BY-SA 4.0. Their licenses and redistribution rights are undocumented; no permission is granted by this repository for them.**

| Retained file | Third-party model |
|---|---|
| `cad/refs/servo.brep.z.b64` | Generic MG90-A servo (not exact DMS-MG90) |
| `cad/refs/xiao.brep.z.b64` | XIAO nRF52840 v3 |
| `cad/refs/wio.brep.z.b64` | Wio-SX1262 for XIAO V2 |
| `cad/refs/transistor.brep.z.b64` | BC547B transistor |

The [manifest](../cad/vendor_models/manifest.json) preserves archive/member identifiers, original STEP hashes and decoded BREP hashes. Attribution and uncertainty are preserved; possession of an archive is not permission. The exclusions also apply to decoded references and third-party geometry embedded in full assembly STEP exports. Do not present an entire reference-containing pack as freely reusable: obtain permission from the relevant rights holders or replace/remove their models before redistributing that geometry. Owner-designed printable parts are distinct from these references.

The generator uses the committed BREP automatically; original owner ZIPs are not required. Optional STEP extraction is for matching trusted archives only. Do not overwrite references with a similarly named model without checking provenance and hashes. [Reference notes](../cad/vendor_models/README.md) describe their scope.

## No warranty or safety qualification

Materials are provided **as-is, without warranty**, subject to the disclaimers and liability limitations in the applicable license. This is a decorative prototype, **not a safety device**, alarm, obstacle detector or real-door controller. Licensing is not certification of physical fit, electrical safety, radio reliability or secure door status. Follow the [power and USB safety checks](wiring.md#power-and-usb-c) and [installation precautions](assembly.md#5-wiring-and-checks-before-installation).

## Contributions

Before submitting reused content, resolve permission for that content and identify its license. For permitted contributions:

1. Describe the problem, exact board/part variant and what you actually measured.
2. Keep changes small and avoid speculative firmware/mechanical refactors.
3. Run the [clean-checkout CAD checks](printing.md#generate-from-a-clean-checkout) and [both firmware builds](firmware.md#build-without-hardware) for relevant changes.
4. Check local links **and fragments**, JSON/SVG syntax and accidental personal data with `python tools/check_public.py`.
5. Report numeric tests separately from physical fit, flashing and radio results. Never present an unperformed bench/soak/range test as proof.
6. Preserve vendor attributions and uncertainty. Do not publish private serial logs, SSIDs, tokens, addresses or images with EXIF/location data.

Safety, accessibility and data-loss protections are not optional simplifications. Do not add a real-door actuation path to a decorative display.
