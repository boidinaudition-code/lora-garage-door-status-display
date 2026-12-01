# Parametric CAD

Start with the complete [CAD/printing and reproduction guide](../docs/printing.md), then [assembly](../docs/assembly.md). Run commands from the repository root.

```sh
python -m pip install -r requirements.txt
python cad/generate_cad.py
python cad/generate_fit_coupons.py
```

CPython 3.11; CadQuery 2.8.0 and trimesh 4.11.1. Outputs: **13 STL**, **16 STEP**, **4 coupons** in ignored generated directories. Source dimensions and tests are authoritative, not historical revision labels in filenames. Shell nominal footprint **105.6 × 85 mm**, door55 mm; **all dimensions and unresolved fits** are described in the guide. Digital validation is not physical qualification.

- [Generator](generate_cad.py) and [coupon generator](generate_fit_coupons.py)
- [Dimension data](bom_dimensions_v1.json), [source confidence catalogue](component_dimensions_sources_v7.json), [historical purchasing data](hardware_bom_v5.json)
- [Embedded BREP references](refs/README.md), [vendor provenance](vendor_models/README.md)
- [Complete generation and validation sequence](../docs/printing.md#generate-from-a-clean-checkout), [workflow](../.github/workflows/cad-validation.yml)
- [Licensing: CC BY-SA 4.0 design sources (including CAD Python) and generated parts; third-party models excluded](../docs/rights.md)

No original owner archive is required. Leave optional local STEP overrides absent for reproducible generation. Do not mix stale generated files from earlier designs into the exact-count checks. Export basenames stay compatible even where they contain French or `V2`; they do not instruct you to build an older design.
