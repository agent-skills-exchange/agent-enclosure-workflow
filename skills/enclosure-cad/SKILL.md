---
name: enclosure-cad
description: Design parametric enclosure shells around measured, rigidly registered boards, displays and connectors.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Enclosure CAD

Read the [project contract](project-contract.json) for required phase links and
project adapter evidence. Phase links are procedural, not package-install edges.

Use after measured intake and before assembly/verification. Coordinate phase
order with [enclosure-product-loop](../enclosure-product-loop/SKILL.md).

## Geometry invariants

- Lock board/module revision, units, rigid rotation/translation and handedness
  before pad, hatch, I/O or shell sizing. Imported hardware is not mirrored,
  scaled, clipped or re-posed to hide interference. Shell geometry adapts.
- Display glass, module outline, stack height and flex mating features each
  need cited evidence. Mark unresolved dimensions PLACEHOLDER; conflicting
  drawings/STEP/measurements stop the affected design decision.
- No unintended interpenetration. Check board containment, bosses, connectors,
  displays, lids and assembly paths. Cutouts require actual requirements or
  explicit design approval, not a way to conceal undersized geometry.
- After connector registration is approved, an off-centre well is fixed by
  growing/shifting the well, not moving the board. Preserve canonical pose
  across every derived concept and invalidate exports after pose changes.
- Internal flex channels remain inside the shell. Clamp origins/edges to wall
  clearance and assert containment; exterior apertures need explicit requirements.
  Do not remove the clamp to chase a connector alignment problem.
- Measure the visible annotated flex/mating feature rather than a convenient
  hinge centre. Prefer actual source flex geometry; flat/folded variants are
  exclusive. Synthetic display ribbons are planar developable strips, not
  twisted boxes, and must be labelled illustrative.
- Rigidity, minimum walls, floors, ribs and fastener support reflect material,
  process and load requirements. A plausible picture is not structural evidence.

## Tool and output contract

OpenSCAD is one suitable parametric-shell tool; FreeCAD is one suitable STEP
measurement/meshing tool. Select qualified tools for the project rather than
assuming a particular workstation, remote service, executable path or version.
The package installs neither tool. Pin selected implementations and retain the
project's exact tool/version/dependency records before repeatable execution.
Do not import an unnecessarily large assembly merely to eyeball a fit.

When preparing model libraries, populated PCB views or a recipient archive,
read [CAD handoff and model completeness](cad-handoff.md). Keep preview, render,
component completeness, fit and physical acceptance distinct.

Use labelled top/side diagrams with axes, key dimensions and assembly paths for
spatial decisions. Keep beauty solids distinct from actual printable chassis.
Review print and beauty images, actual mesh evidence and local assembly views
before [verification](../enclosure-verify/SKILL.md) and sharing.
See [assembly design](../dfm-assembly/SKILL.md), [detail](reference.md) and
[adapter requirements](../../docs/adapter-contract.md).
