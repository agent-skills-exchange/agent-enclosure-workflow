---
name: enclosure-product-loop
description: Navigate measured enclosure requirements, board intake, CAD, assembly, verification, review and prototype handoff.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Enclosure product loop

Read the [project contract](project-contract.json) for required phase links and
project adapter evidence. Phase links are procedural, not package-install edges.

Use this phase index to coordinate enclosure work; sibling skills own the depth.
Load only the phase needed, not the entire collection as always-loaded policy.
The host's authority, safety and project approval rules remain in force.

## Phase order

1. Establish hardware/software requirements, intended use and next milestone.
   Keep document revision, engineering readiness and authority to manufacture
   separate. Work on software can proceed without inventing mechanical facts.
2. Intake exact board/module/display revisions, manufacturer drawings and STEP
   sources. Cite critical dimensions; unresolved values stay PLACEHOLDER.
   Contradictory sources require reconciliation, not averaging or silent reuse.
3. Reuse qualified prior intake scripts/designs. Establish a rigid hardware pose
   and handedness before shell, well, hatch or aperture changes. No mirroring,
   scaling, clipping or move-to-fit treatment of imported hardware.
4. Design using [enclosure-cad](../enclosure-cad/SKILL.md). The shell grows around
   locked hardware and the separately evidenced display stack.
5. Apply [dfm-assembly](../dfm-assembly/SKILL.md): fit, connector faces, accessible
   assembly, service, repair, rigidity, production process and assembly cost.
6. Plan artwork lands early with project-owned licensed artwork; final
   dimensional/production approval is separate from visual preference.
7. Run [enclosure-verify](../enclosure-verify/SKILL.md), including geometry,
   independent position sanity, reviewed images and readable marks.
8. Use [design-share-3d](../design-share-3d/SKILL.md) for a consistent visual
   package and authorised sharing. A successful upload is not a review verdict.
9. Before printing, complete the project-specific pre-print checklist, verify
   exact source/export/slice identities and obtain the required operational
   approval. Dry-fit hardware first; a cosmetic demonstration is a separate job.
10. Feed measured physical failures into CAD, repeatable checks and checklists.
    Freeze the measured assembly and remaining risks for production handoff;
    laboratory prints do not qualify production or certify a product.

## Handoff rules

Keep one canonical assembly registration across every affected concept. A pose
change invalidates all derived variants that use it; rebuild and reverify them.
Designate writers for contended CAD/publication outputs so concurrent work cannot
overwrite approved sibling changes. Report the actual executor for heavy jobs;
never assume that a laptop, remote alias or saved success authorises execution.

Do not delete real hardware to fix a bad derived mesh. Obtain the source owner's
drawings/captures and repair filtering or registration. A request to hide a part
in a review scene is not permission to remove it from the physical assembly.

Reference: [process and prototype guidance](reference.md) and
[required project adapters](../../docs/adapter-contract.md).
