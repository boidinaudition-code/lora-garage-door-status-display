# Vendor-model provenance and rights

The [manifest](manifest.json) records original archive/member names, STEP hashes, BREP hashes and design reference information for four user-supplied models: generic MG90-A, XIAO nRF52840, Wio-SX1262 and BC547B. Original creators and public redistribution grants remain **undocumented**. No new license is applied. [Rights notice](../../docs/rights.md).

The encoded BREP files in [refs](../refs/README.md) are sufficient for fresh-clone generation. The generator requires references; it does not silently produce a complete assembly without them. Original archives are not a public prerequisite or a promised download. `import_vendor_archives.py` is an optional tool for trusted matching archives; verify original hashes before replacing references, and avoid local STEP overrides for the canonical build.

Model bounding boxes are geometry evidence, not measurements of delivered hardware. Nominal source frames differ: generic servo XYZ33.4/32.5/12.22, XIAO22.482/4.46/17.78, Wio17.78/22.316/7.642, BC547B4.08/3.05/12.8 mm. Actual screws, horn splines, antenna, connectors and component variants still need measurement. See [source confidence](../../docs/printing.md#source-confidence).
