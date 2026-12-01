# Gate matrix

Applicability is determined from the actual milestone and features, not from
whether tooling happens to be installed. A required applicable gate cannot be
omitted because its adapter or evidence is missing. Mark genuinely inapplicable
items with a reason supported by the project requirements; keep that separate
from an exception requiring the host's actual approval process.

| Gate | Trigger and required evidence |
| --- | --- |
| spec-fit | Intake/dimension change: drawings, STEP or controlled measurements for every critical value; unresolved values remain PLACEHOLDER. Stop on conflict. |
| dual-source-position | Before print: cross-check critical centres, offsets, apertures, bosses and passages against an independent source. Two exports of the same unchecked calculation are not independent. Resolve disagreements within the agreed tolerance. |
| handedness | Pose/landmark change and before affected review exports: rigid transform only, correct landmark order and connector edge; no mirrored hardware. Rebuild every variant using the changed pose. |
| fit-registration | Actual hardware/display revision and canonical pose match the assembly; shell adapts, including well margins. |
| no-interpenetrate | Before assembly/print/review: solids, pads, board, bosses, connectors and assembly path are compatible; only approved apertures. Bounding boxes alone do not establish this for arbitrary solids. |
| passage-wall-clamp | Every internal route/clearance change: complete passage remains within the intended shell wall boundaries, with qualified bounds/assertions and measured clearance. |
| io-apertures-flush | Connector/aperture change: correct face, insertion path and measured mouth gap/recess against project tolerances; actual plug space and cable access. |
| mesh-integrity | Before printing: closed manifold mesh, outward orientation/positive volume, expected component count and dimensions, no self-intersections or unintended islands. A multipart assembly can have several intended parts; each print part must meet its declared topology. |
| structural-rigidity | Before print/handoff: evidence appropriate to material, walls/floors, loads, joints and manufacturing process; physical results when the milestone requires them. |
| image-packs | Every relevant geometry/appearance change: actual print/beauty outputs at fixed views, read by the reviewer; record exact source/export identities. |
| readable-marks | Before review publication: outside-readable front art/display/badge and rear molded marks, confirmed in actual images. Look/Inspect pipelines can require different UV flags; never copy them blindly. |
| inspect-visual | Requested fit review: qualified local presets, automatic applicable gates first, then inspect residual images; label connectors with reference designators and keep alternative flex states exclusive. |
| export-orientation | Review exports: actual axes, face, scale, units, display direction and intended parts match the declared viewer/assembly contract. |
| portal-smoke | Before and after sharing: required navigation/views/toggles/deep links/mobile layout work without blocking script errors; inspect screenshots rather than assuming a fetch proves rendering. |
| coupon-physical | After a calibration/coupon print when used: known scale, material/process and measured dimensions. A photo forced to the nominal CAD size cannot independently measure shrinkage. |
| pre-print | Before sending a print: exact intended variant, mesh/fit/handedness/I/O evidence, independent position sanity, slicer orientation/support/settings and required operation approval. |
| iterate-package | Before publication: every affected output and gate matches the same current source/pose; no stale sibling defaults, artwork, stills or exports. |
| production-handoff | Before production recommendation: measured frozen assembly, known limitations, manufacturing review and the project's required engineering sign-offs. |

Record automated mesh wall-thickness, overhang, OCR and pixel-golden checks as
unavailable unless implemented and qualified. Required wall/overhang/readability
assessment still needs real evidence by the appropriate project method. A mesh
smoke test is not a full wall analysis. Browser pixel goldens are not mandatory
by default; structural checks, fixed views and actual image review remain required.

For actual simulation work, record loads, constraints, material/anisotropy,
solver/mesh identity, convergence and limitations. Ranking a rib design is not
a certified stress result, a mount load rating or evidence of creep resistance.
