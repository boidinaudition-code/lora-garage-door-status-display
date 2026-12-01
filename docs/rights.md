# Rights, provenance and contributing

## No blanket reuse license

**No project LICENSE file has been supplied.** Public visibility does not grant a general right to reuse, modify or redistribute this code, CAD, documentation or media. Ask the owner for permission and a licensing decision before reuse or redistribution. This repository is not advertised as freely licensed open source. No new license is applied by the documentation refresh.

The owner's photos/video document the prototype; supplying them is not a blanket media license. Dependency software has its own licenses, which do not automatically license this project's materials.

## Third-party geometry

Four user-supplied STEP geometries are retained as losslessly compressed/base64 BREP in [cad/refs](../cad/refs/README.md): generic MG90-A servo, XIAO nRF52840, Wio-SX1262, BC547B. The [manifest](../cad/vendor_models/manifest.json) preserves archive/member identifiers, original STEP hashes and decoded BREP hashes. **Original authors and public redistribution grants are not documented.** Existing attribution and uncertainty are preserved; possession of an archive is not permission. Full reference-containing STEP exports inherit this unresolved issue. The owner must establish permission or decide how to replace/remove third-party models before presenting the entire pack as freely reusable.

The generator uses the committed BREP automatically; original owner ZIPs are not required. Optional STEP extraction is for matching trusted archives only. Do not overwrite references with a similarly named model without checking provenance and hashes. [Reference notes](../cad/vendor_models/README.md) describe their scope.

## Contributions

Before submitting reused content, resolve permission for that content. For permitted contributions:

1. Describe the problem, exact board/part variant and what you actually measured.
2. Keep changes small and avoid speculative firmware/mechanical refactors.
3. Run the [clean-checkout CAD checks](printing.md#generate-from-a-clean-checkout) and [both firmware builds](firmware.md#build-without-hardware) for relevant changes.
4. Check local links **and fragments**, JSON/SVG syntax and accidental personal data with `python tools/check_public.py`.
5. Report numeric tests separately from physical fit, flashing and radio results. Never present an unperformed bench/soak/range test as proof.
6. Preserve vendor attributions and uncertainty. Do not publish private serial logs, SSIDs, tokens, addresses or images with EXIF/location data.

Safety, accessibility and data-loss protections are not optional simplifications. Do not add a real-door actuation path to a decorative display.
