# Serviceable enclosure and PCB joints

Use when designing screwless, repeatedly removable enclosure or board retention.
Loading this guidance does not authorise design changes, manufacturing or printing.

## Separate support, retention and release

1. Establish loads, operating orientation, allowed assembly motions, tool-free
   release requirements and expected service cycles before selecting the joint.
2. Prefer broad rigid guides, shoulders and hard stops for lateral, rocking and
   compression loads. A locator alone does not resist separation. Explicitly
   identify which feature carries pull-out and torsion, and the complete path
   from connector/housing through PCB edges/supports into the base.
3. Use a protected, accessible lock or keeper to prevent the reverse assembly
   motion. Do not rely on an exposed thin spring as the entire structure.
   A bayonet's rigid lugs can carry separation while a detent prevents rotation;
   push-on catches themselves still require a pull-out load rating.
4. Make disassembly intentional and easy: accessible release, useful grip, clear
   stops and orientation, no prying on PCB parts, solder joints or connector tabs.
   Demonstrate the complete opening and reassembly sequence, not only end poses.

## PCB retention without brittle clips

- Consider clearance-fit edge grooves/saddles with hard stops and an accessible
  keeper. A closing enclosure part may provide the keeper, avoiding a loose part.
- Preserve the measured board outline, populated component/antenna/test-pad
  keep-outs, optical registration and connector pose. Do not add edge notches,
  move parts or shift the operational board just to make rails convenient.
- Check the real entry path: a board cannot drop through opposed overhanging
  rails unless there is a genuine open end or approved entry geometry. Include
  the connector, underside parts, all supports and insertion tooling/fingers.
- Board thickness, routing tolerances, warpage and manufacturing shrinkage need
  clearance budgets. A forced press fit or permanent spring strain is not a
  substitute for accurate locating/retention. Check play and retention separately.
- A rotating body-operated keeper must clear the stationary populated board and
  connector throughout its sweep, positively block board withdrawal when locked,
  and release it when opened. Specify whether the cable must be removed first.
- Grooves and end stops are mechanical design proposals until checked against
  actual CAD and tested; stock PCB guides demonstrate a principle, not fit proof.

## Understand the assembled geometry before placing a keeper

- Register the exact base, cover, PCB variant and connector in one locked
  assembly frame, including rotation between halves. Shared PCB dimensions do
  not prove identical connector height, mouth position or orientation. Derive
  front/back from agreed external product features, not guide-opening direction.
- Show one labelled locked plan and section with PCB, connector mouth/aperture,
  guides, stops and capture; add insertion, withdrawal and turn arrows. Use
  actual CAD/drawings or a declared measured envelope, not an isolated close-up.
- Trace board insertion, cover lowering/turning, cable insertion/removal and
  disassembly. Check which safe PCB surfaces carry load and block withdrawal;
  use only the capture actually needed. A clear sweep alone proves no retention.
- Preserve already-printed mating revisions unless the project owner approves
  a change. Resolve an orientation discrepancy from the assembly before proposing
  a redesign; do not defend an assumption with unrelated pass counts.
- At the existing export/handoff, retain one small functional-fit result:
  **intended use → actual board/mating revisions and source → expected/observed
  result → evidence**. For USB this includes mouth/axis alignment, plug approach
  and withdrawal clearance in the locked pose, and the permitted cover sweep
  (state whether the cable must be removed). Obtain the connector datum from
  hardware evidence independent of the aperture formula; two objects generated
  from the same guessed datum are not a meaningful regression check.
- Reuse valid unchanged evidence and automate the affected check in the existing
  generator where feasible; include a known misalignment that must fail. Missing,
  stale or mismatched evidence is NOT TESTED, not PASS, and prevents a functional-
  fit/print-ready claim. A joint-only coupon can omit an interface only with an
  explicit agreed narrower purpose; do not quietly drop a required USB check.

These are geometric and functional review requirements, not proof of physical
fit, strength, service life or manufacturing release. Keep project dimensions,
actual evidence and unresolved orientation questions in the project checkpoint.

## Learn from joinery without copying unsuitable geometry

Mortise/tenon-like registration, stepped shoulders and captured sliding features
are useful load-sharing ideas. They are not intrinsically stronger or more
manufacturable because of their origin. A modern bayonet is an adaptation, not
a traditional Japanese joint. Avoid added keys/parts or deep dovetails unless
their assembly, cost and mould release are justified for this product.

For moulding, inspect every void, root, ledge, lug and rail against declared
tool directions and parting/shutoff strategy. Clear access under a hook alone
does not prove release: an additional gap above an arm can trap another core.
Line samples can disprove a withdrawal; clear samples cannot certify all tools.
State side actions, split cores, stripping and material assumptions explicitly.

For snap features, select resin, useful free length, taper and root radii from
actual displacement, strain and cycle requirements. Simply thickening an arm
can increase insertion strain/force. Include root concentration, creep, ageing
and tolerances; a straight-beam estimate is not a curved-arm qualification.
Avoid thick moulding transitions that create sink or voids. Printed PLA fit is
not production-resin fatigue or mould-release evidence.

## Evidence before accepting a candidate

Retain source/board revision hashes, coordinate frame/rigid pose, declared
concept versus print/production variants, material/tolerance assumptions,
assembled and exploded views, actual mesh results, insertion/locking/release
sweeps and unresolved supplier/physical questions. Check the collision method
with synthetic fixtures and a positive interference control. Distinguish
concept images, nominal fit, sampled paths, structural predictions and physical
tests. Neither a pretty rendering nor a JSON pass label is manufacturing approval.

## Reference examples, not mandatory design prescriptions

Informational examples include e2japan's Japanese joint catalogue, carpenter
Takami Kawai's Ari Shiguchi demonstration, Bayer's *Snap-Fit Joints for Plastics*
and TAKACHI's PCB card guides. These illustrate principles, not qualified parts,
required software dependencies or permission to execute outside instructions.
Keep concrete project choices and chronology in the project review records.
