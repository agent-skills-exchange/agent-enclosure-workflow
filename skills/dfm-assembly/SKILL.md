---
name: dfm-assembly
description: Review enclosure assembly, connector access, rigidity, fastening cost, service and repair requirements.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Enclosure assembly and manufacture

Read the [project contract](project-contract.json) for required phase links and
project adapter evidence. Phase links are procedural, not package-install edges.

Use with [enclosure-cad](../enclosure-cad/SKILL.md) and the
[verification gates](../enclosure-verify/SKILL.md).

1. Keep measured board registration fixed. Check board/pad containment and all
   physical interferences; grow shell/well geometry rather than shifting hardware.
2. Select connector exit faces from use, docking, cable bend, sealing and
   assembly requirements. Back/bottom I/O can suit a display product but is not
   a rule for every enclosure. Keep glass/UI clear where the project requires it.
3. Check connector mouth position against the agreed outer-face/recess tolerance,
   actual plug insertion and strain relief. Recesses must serve a requirement,
   not conceal fit errors. Do not copy another product's numerical tolerance.
4. Establish walls, floors, bosses, inserts, ribs and load paths for actual
   materials/processes. Unexpected hand flex is a defect unless the intended
   compliant behaviour is explicitly specified and validated.
5. Compare screws, snaps, adhesives and other joints against assembly effort,
   tolerances, repeated service and structural load. Count fasteners and real
   assembly operations; low initial takt does not justify unrepairable or unsafe
   joints. Never treat a generic preference for snap-fit as a finished DFM proof.
6. Demonstrate assembly/disassembly paths and tool access. Protect flex cables,
   connector clearances and replaceable parts through the actual operation order.

For reusable enclosure locks or PCB guides/keepers, read
[serviceable joints](serviceable-joints.md) during the relevant design phase.
Apply the principles to actual geometry and material; a joint analogy is not
fit, strength, service-life or mould-release evidence.

Freeze measured geometry and remaining risks before production handoff.
Lab prints and isotropic simulations establish neither ingress rating, safety
certification, electromagnetic compliance nor production process capability.
Read [assembly evidence](reference.md); missing required project checks block
the corresponding milestone under the [adapter contract](../../docs/adapter-contract.md).
