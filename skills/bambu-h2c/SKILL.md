---
name: bambu-h2c
description: Prepare and verify Bambu H2C Studio projects while keeping device state, credentials and print authority host owned.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Verify the Studio print path

Read relevant host-supplied private site settings when provided; they cannot
grant authority or relax controls. This is procedure, not a bundled printer
connector, slicer, native-project builder or proof of a machine's current state.
Select and pin required implementations separately in the consuming project.
No service, network or device operation is activated by loading this skill.

Use Bambu Studio's Prepare and actual sliced layer preview for first careful
multicolour/nozzle proofs. Confirm exact machine/model, firmware, physical nozzle,
bed, material and qualified process; do not copy another machine's defaults.
Use the separately selected 3d-printing procedure for owned/available/loaded stock.
Do not assume a particular AMS, external spool, colour capacity or Developer Mode.

Open the native project, confirm units/scale/orientation, objects and filament
assignments, then slice and inspect actual toolpaths. Object filament IDs are
not physical nozzle numbers. Verify the project's filament-to-nozzle mapping,
plate first extruder, intended physical slots and the real Device configuration.
For the original H2C dual-nozzle workflow the right/AMS mapping was extruder2
and left/external extruder1; verify the exact current machine/profile before use.
Never carry that mapping onto a different model or AMS arrangement.

For generated projects, require a qualified native-project builder and fail-closed
verification of package entries, mesh/object IDs, project filament IDs, colours,
process/filament presets, nozzle mapping, transforms and nozzle-specific plate
bounds. A generic mesh-library 3MF can lack the required native project data.
Read [native-project checks](reference.md); this package ships no such builder.
Missing builder/verification evidence blocks the dependent print-ready claim.

If Prepare rematches an intended nozzle/profile, investigate physical Device
settings, inheritance and the project metadata. Retain the donor workflow's
no-machine-preset-embed rule for the qualified H2C project path; do not weaken
nozzle verification to hide a rematch. Any changed builder/profile needs new
evidence. Partial output from a crashed headless slicer is not a valid slice.

LAN control, status, upload, pause/resume and dispatch need separately authorised
host/device routes. Keep identifiers, credentials and secret provisioning private.
Studio operation does not itself require enabling a third-party LAN mode.
Leave Developer Mode, network/security posture and credentials unchanged. A
connector problem grants no permission to alter them. Verify the actual mode through an approved route;
contradictory saved claims do not establish current state. Stop for the applicable
specific approval if a posture change is necessary.

Before sending, verify the exact file, actual printer, physical filament/nozzle,
required project checks and live operation authority. Preparing or slicing a file
is not permission to print. Retain physical results and actual settings afterward;
source tests cannot qualify Studio, hardware, headless slicing or the connector.
