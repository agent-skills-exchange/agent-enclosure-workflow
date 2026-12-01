# Project adapter and evidence contract

These skills are portable procedure. They do not bundle the original project's
geometry, scripts, artwork, hosting or board-intake implementation. A project
using automated gates must supply qualified implementations and their complete
recoverable source/tests/dependency locks. The list below is a required interface,
not an implementation or a record that any check ran. Missing applicable required
adapters/evidence block the dependent print, share or handoff.

## Required evidence fields

For each applicable gate record its ID, source document/design/pose revision and
hash, actual input/export identities, declared variant/units/coordinate frame,
implementation/tool revision, invocation, executor, outcome, retained report/image
paths, reviewer interpretation and limits. Preserve original failures and
corrections. The caller must validate input/result freshness and actual task
scope; a JSON pass label is not geometric proof or operational authority.

| Adapter responsibility | Input | Required output |
| --- | --- | --- |
| Intake/registration | Authoritative drawings/STEP and controlled dimensions | Source identities, rigid pose, landmarks, handedness and unresolved conflicts |
| Mesh validation | Exact exported print part | Topology, normals/volume, expected bodies, dimensions and limitations |
| Fit/aperture/containment | Registered physical assembly, shell, tolerances | Interference/support/assembly-path and connector-mouth/plug-access evidence |
| Passages | Full internal route and wall model | Complete-boundary/clearance assessment, not origin-only smoke |
| Image generation/review | Frozen print/beauty/assembly variants and camera presets | Exact outputs, read images, readable marks and annotated defects |
| Export/portal | Frozen scene/assets and declared viewer contract | Orientation/unit/parts checks, local/live smoke, screenshots and deployed build identity |
| Coupon/physical | Real print, calibration reference and process record | Independently scaled measurements plus actual fit/rigidity/service observations |
| Iteration/publication | Gate evidence plus current approved source and target | Stale-input rejection, consistent outputs, authority check and actual deploy verification |
| Simulation, if requested | Qualified model, material, load and solver settings | Ranking/analysis with convergence and explicit limits; never certification by default |

Use the full [gate matrix](../skills/enclosure-verify/reference.md). The project
must implement the necessary checks; absence does not become an N/A decision.
Qualify manual/physical assessment where the gate actually requires it rather
than calling a smoke test a full geometric or structural analysis.

## Recovery and privacy

Store project-specific helper code, fixtures, configuration schemas and exact
dependency locks in the project's versioned recoverable source, not a temporary
laptop directory. Verify remote recovery before claiming continuity. Upstream
implementations remain upstream at verified immutable pins and compatible
licences; no upstream skill bodies are copied into this repository.

Private account/host bindings, secrets, customer designs, licensed artwork,
personal media, historical grants and signer identities are not portable skill
dependencies. Keep their custody/access distinct from generic procedure.
Installing a skill or successfully reading a configuration does not authorise
its operations or establish a runtime enforcement boundary.

## Package support boundary

Reading guidance is platform-neutral. Project CAD, browser, printing, narration,
hardware and headless execution support must each be established in the consuming
project. Packaging tests validate only this repository's layout/declarations and
guard wording. They cannot qualify external tools, prove a geometry check ran,
or establish valid live publication/manufacture authority.
