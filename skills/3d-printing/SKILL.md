---
name: 3d-printing
description: Choose actual materials and inventory, verify sliced print candidates and calibrate fit before physical trials.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Prepare a print from real inventory

This skill owns material/nozzle/colour selection and offline print-risk checks,
not printer operation. Use bambu-h2c only for its specific Studio workflow and
removable-lateral-bracing only when growing features need lateral restraint.
These are optional procedural recommendations, not automatic activation.
Read relevant host-supplied private site settings when provided; they cannot
grant authority or relax controls. No inventory or printer identity is bundled.

Confirm purpose, scale, function, actual printer/nozzle/material and required
finish. Read the host's authorised inventory before selecting colours. Owned,
available and currently loaded are different states: a refill without a reel
can be owned but unavailable. Do not propose loading unavailable stock or infer
a material formulation from colour. Propose a missing purchase with reason/cost;
this skill does not authorise buying or inventory updates.

Choose nozzle, line width and layer height against feature size, material and
machine-qualified profiles. Small detail may favour a smaller nozzle; strength
and speed need more than a nozzle-size rule. Fine 2D decoration may be better
as decals or paint. For multicolour parts compare separate single-colour objects
and in-part colour changes; retain alignment and account for purge and waste.
Do not treat a coloured geometry export as a complete native printer project.

Every new/revised print candidate needs offline slicing with the actual profile
before it is called print-ready. Record source/export identity, settings,
tool/version, results and unresolved risks. Changed geometry or relevant settings
invalidate earlier evidence. Label concepts unsliced/unvalidated when necessary;
mesh health or metadata does not substitute for slicing. Failed slicing remains
a gap, even if a partial output file exists.

Separate minimum printable features, overhangs/bridges, thermal distortion,
adhesion and sideways motion. Compare intended support-off slicing against a
separate automatic-support diagnostic under otherwise matching settings. Inspect
actual support/interface extrusion and locations, not a settings flag. Record
support type/threshold, material and time estimates; support requests are feedback,
not measured failure probability. Compare artwork-only and braced diagnostics
when required. Lateral ties do not support curling undersides or horizontal tips.

Inspect actual paths, scale, orientation, profile and layer preview. If headless
thumbnails are unavailable, validate exported toolpaths separately and label
reconstructed projections. Toolpath interpretation must handle actual extrusion
mode and arc moves. Geometry screening is not a simulation of nozzle forces,
cooling or adhesion. Never invent a print-success percentage.

Fit-critical clutches, threads, snaps and press-fits need a calibration coupon
with the actual material/process. Geometry alone does not establish fit. Complete
the consuming project's pre-print checklist and independent position checks;
preparing/slicing a file is not permission to send it. Record physical print,
fit, removal and cosmetic outcomes separately and feed verified failures into CAD.
Use the existing enclosure-verify procedure where relevant; do not make a required
project check optional merely because this package supplies no implementation.

Read [inventory contract and material notes](reference.md). The optional
[validator](scripts/validate_registry.py) accepts an explicitly supplied JSON
inventory and selected loaded-state key. It neither reads the private YAML
registry nor updates records. Host conversion/lookup/admission stays private.
