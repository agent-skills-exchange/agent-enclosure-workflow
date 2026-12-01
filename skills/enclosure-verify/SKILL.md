---
name: enclosure-verify
description: Require cited geometry, handedness, mesh, fit, image, readable-mark and sharing evidence before enclosure milestones.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Enclosure verification

Read the [project contract](project-contract.json) for required phase links and
project adapter evidence. Phase links are procedural, not package-install edges.

Verification is a blocking phase of the
[product loop](../enclosure-product-loop/SKILL.md), not a confident visual summary.
Read the complete [gate matrix](reference.md) and
[project adapter contract](../../docs/adapter-contract.md) for the actual milestone.

Record exact sources/variants/tool identities, command/result, evidence paths,
reviewer and limits. Automated geometry checks and actual image review complement
one another: neither a screenshot nor a successful renderer exit proves a fit.
Missing implementation, missing evidence, stale input, conflict or failure means
NOT VERIFIED. Stop the dependent print/share/handoff; do not turn an absent
mandatory check into an optional feature or manufacture a pass receipt.

## Required groups

- Cited dimensions and independent position sanity; rigid registration and
  handedness; fit/clearance/board containment; internal passage wall clearance.
- Actual print-mesh integrity, physical construction/rigidity evidence and
  material/process-aware manufacturing checks before a dry-fit.
- Beauty/print image packs, inspected assembly presets and readable text/marks
  from the correct outside viewpoints; inspect every required image.
- Review-scene/export orientation and consistency, local portal smoke checks,
  matching deployment identity and post-publication verification when sharing.
- Project pre-print checklist and required slice/operation approval before print;
  measured physical feedback afterward. Production readiness is a separate gate.

Use fixed local inspection presets for requested fit pictures; do not launch
unnecessary beauty rerenders or wait on a public CDN merely to inspect a pose.
FEA is optional only when requested and never a replacement for required fit,
mesh, manufacturing or physical checks. Isotropic FEA does not certify FDM.

This skill provides procedure, not geometric checking software or runtime
enforcement. Required project adapters must be recoverable and qualified; their
absence blocks the relevant milestone. Refer to
[design-share-3d](../design-share-3d/SKILL.md) for sharing closure.
