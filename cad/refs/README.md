# Embedded reference geometry

Four user-supplied STEP models are retained as losslessly compressed/base64 BREP:

| File | Source geometry |
|---|---|
| `servo.brep.z.b64` | Generic MG90-A servo, **not** exact DMS-MG90 |
| `xiao.brep.z.b64` | XIAO nRF52840 v3 detailed model |
| `wio.brep.z.b64` | Wio-SX1262 for XIAO V2 model |
| `transistor.brep.z.b64` | BC547B model |

These are **not printable meshes**. The generator automatically decodes base64 → zlib → BREP → CadQuery. Four models contain multiple solids (2/77/39/1 respectively), not four single solids. Geometry is retained; STEP presentation metadata is not necessarily preserved. See the [archive/member/SHA256 manifest](../vendor_models/manifest.json).

A fresh clone needs no original ZIP. Optional local STEP references take precedence over BREP: do not leave unverified overrides in this folder. Original archives are not publicly supplied by this repository.

The simplified XIAO STEP uses one analytical envelope preserving the bounding box, not detailed holes/pads/components. It is an import fallback, not a precision footprint. See [CAD validation and Onshape limitations](../../docs/printing.md#cad-checks-versus-physical-checks).

**Third-party redistribution rights are undocumented.** These four models remain the property of their respective authors and are **excluded from both MIT and CC BY-SA 4.0**, including decoded copies and third-party geometry embedded in assembly exports. They are not relicensed here; provenance does not establish permission. This documentation uses CC BY-SA 4.0. See [Licensing](../../docs/rights.md).
