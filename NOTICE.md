# License scope and third-party exclusions

Copyright (c) 2026 Romain Boidin.

- **MIT** ([LICENSE](LICENSE)): firmware `src/`, `platformio.ini`, `tools/`, `.github/`, `requirements.txt`, repository configuration (`.gitattributes`, `.editorconfig`, `.gitignore`) and Python scripts outside `cad/`.
- **CC BY-SA 4.0** ([full legalcode](LICENSE-CC-BY-SA-4.0)): the owner's design sources and geometry data in `cad/`, including **all `cad/*.py` scripts (not MIT)**, generated owner-designed STL/STEP and coupons, README/documentation, wiring and other SVGs, and the owner's photos/video/GIF in `assets/`. Shared design adaptations must follow ShareAlike. Suggested attribution: **LoRa Garage Door Status Display by Romain Boidin**.
- **Excluded from both MIT and CC BY-SA 4.0**: the following four third-party supplier models, property of their respective authors. Their licenses and redistribution rights are **undocumented**; neither MIT nor CC BY-SA 4.0 grants permission for these models:
  - `cad/refs/servo.brep.z.b64` — generic MG90-A servo;
  - `cad/refs/xiao.brep.z.b64` — XIAO nRF52840;
  - `cad/refs/wio.brep.z.b64` — Wio-SX1262;
  - `cad/refs/transistor.brep.z.b64` — BC547B transistor.

The exclusion includes decoded STEP/BREP copies and third-party geometry embedded in assembly exports. Provenance, archive/member identifiers and hashes are retained in [the vendor manifest](cad/vendor_models/manifest.json); provenance is not permission. Obtain permission or replace/remove the third-party geometry before redistributing it. Third-party dependencies retain their own licenses.

These are separate license scopes, not a dual-license choice for every file. Materials are provided as-is, without warranty under their applicable licenses. This decorative prototype is **not a safety device**. See [Licensing](docs/rights.md) for the directory/file table, attribution guidance, exclusions and limitations.
