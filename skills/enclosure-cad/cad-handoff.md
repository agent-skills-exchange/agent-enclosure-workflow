# CAD handoff and populated-model completeness

Load when preparing geometry libraries, model viewers, print parts or a recipient
archive. This is procedural guidance, not a CAD job, installed adapter or proof
that a design fits. Existing project permissions and verification gates remain.

## OpenSCAD handoff: libraries, viewers and print parts

Keep geometry libraries separate from ready-to-open entrypoints. A library
defines modules; it must not emit an unconditional top-level `import()` or
other unsolicited solid. Imports of component meshes belong inside the
component module. The complete-board viewer explicitly calls the assembly
module, including the PCB substrate exactly once. Defining that module alone
does not display it; a component-only mesh is not a complete PCB model.

Provide obvious named entrypoints for base, top, complete PCB, board-only fit
dummy and review assembly. Set library selectors to an explicit non-rendering
mode when composing parts, rather than relying on an incidental default.
Keep millimetres, board thickness/outline, pose and print/review variants clear.
Label component-only assets as dependencies, not printable board substitutes.

Before sharing, extract the actual ZIP into a fresh folder and open/render its
entrypoints using only bundled relative dependencies. Check F5/preview and
F6/export where supported, missing files, duplicate top-level solids, PCB-body
presence, expected part counts, scale and orientation. Inspect the resulting
images; a nonempty export containing only components is not a pass. Confirm
board-only output dimensions against the authoritative PCB, and base/top
exports against the exact saved print meshes. Include a short START-HERE map.
Preserve failed packs and source identities; do not silently alter a frozen
handoff. Record the correction in a new revision. These checks are procedural,
not evidence that every consuming project automatically enforces them.

A detailed imported mesh that displays in preview may still be open/non-manifold
and rejected by CGAL during Render. Check preview and render separately. Never
accept an export that silently lost components. Preserve the native model;
qualify a repaired solid or explicitly document any closed-envelope proxy and
the preview/render distinction. Do not present proxies as detailed supplier
geometry. Test asset resolution from the recipient's entrypoint directory,
not only beside the internal library that declares the import.

## Populated PCB completeness: BOM-to-model reconciliation

Never call a populated PCB model complete merely because preview/render succeeds,
the substrate exists, or an STL is nonempty. Use the exact revision's fitted BOM
to enumerate required reference designators, then reconcile each with the PCB
footprint, fitted/DNP status, model source, rigid transform and exported geometry.
Build the component assembly from that explicit mapping, not an unchecked mesh
collection. Flag BOM/PCB identity disagreements; do not silently infer that a
missing model means a component is not fitted. Pads and test points with no body
need a recorded reason, not a fictional component solid.

USB/power connectors, LEDs, buttons and other enclosure-critical parts require
explicit presence, orientation and extent checks against the PCB/drawing in both
preview and render. Inspect the connector mouth and board-edge overhang visually.
A missing component must fail the completeness check. A declared dimensional
envelope can support a limited review but does not establish detailed-model
completeness or actual plug fit. List every missing, approximate or excluded part
by reference designator in the handoff; do not describe a proxy as a supplier model.

When replacing a component STL, preserve its original units/frame/origin and
the existing downstream rigid transform. Supply the requested standalone file,
not only a screenshot or wrapper, with provenance and a new pack revision. Keep
board-only printable gauges separate and unchanged unless explicitly requested.

Before creating substitute geometry, follow the PCB project's full model path:
footprint assignments, BOM identities, supplier caches, model-intake manifests
and scene/export packaging code. A missing KiCad `(model ...)` assignment does
NOT prove supplier CAD is unavailable; a separate PCB viewer may already attach
it. Search component identities AND the source pipeline, not only STEP filenames.
Reuse PCB-owned assets and rigid registrations directly, with their original
qualification notes. Never silently replace available supplier meshes by boxes.

Keep an explicit PCB-to-enclosure interface binding the current PCB/BOM hashes,
reference/MPN/LCSC identities, source-asset hashes, registration owner/version,
current component poses, units/frame and unresolved qualification. Fail stale
or mismatched inputs and consume current PCB positions rather than historical
scene poses. Preserve read-only PCB/frozen-source boundaries; an enclosure
adapter may reference PCB-owned data without modifying the board. Distinguish
asset availability, successful preview, closed-solid renderability and physical
fit: none proves the others.
