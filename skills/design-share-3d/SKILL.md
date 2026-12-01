---
name: design-share-3d
description: Prepare consistent beauty, inspect and still views, verify them, and share 3D concepts only under live publication scope.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Review and share a 3D concept

Read the [project contract](project-contract.json) for required phase links and
project adapter evidence. Phase links are procedural, not package-install edges.

Use after [CAD](../enclosure-cad/SKILL.md) and the applicable
[verification gates](../enclosure-verify/SKILL.md). This skill supplies no portal,
renderer, hosting credentials or permission to publish.

1. Freeze exact design/pose/variant and intended audience. Mark concepts
   PLACEHOLDER where appropriate; keep actual hardware distinct from display-only
   dress and beauty geometry distinct from printable structure.
2. Render qualified beauty/print views and build a review scene with Look,
   Inspect and Still views, or documented equivalents. If an interactive product
   UI is part of the concept, retain and test it rather than reducing it to an
   unlabelled static image. Name the actual permitted executor; serialise writers
   where their outputs contend. Host/tool selection remains project configuration.
3. Run applicable geometry/image/mesh/readable-mark/orientation gates. Inspect
   actual images from correct outside viewpoints, not only file sizes/UV flags.
   Use local review presets first for annotation/fit corrections.
4. Verify the review experience locally, including navigation, toggles, still
   paths, deep links, mobile presentation and script errors. Update the still
   when its source scene/export changes; a new GLB does not refresh its PNG.
5. Inspect the outgoing pack for secrets, private designs, media rights and
   audience suitability. Public versus named-only access is an explicit decision,
   not a consequence of choosing a convenient hosting tool.
6. Publish only under live authority binding the target, material and operation.
   Neither historical approval, review success nor this skill grants permission.
   Preserve existing permissions and approved sibling improvements. A publication
   failure does not authorise another endpoint or weaker security.
7. Verify the actual deployed source/build identity and assets, then run required
   live smoke/readability checks. Report a share as usable only after those pass;
   keep a pending upload/deploy distinct from delivery. If a previously working
   concept regresses, inspect the changed candidate/deployment before blaming
   the viewer; remediate only within actual rollback/change authority.

When public discovery is requested, supply static title/description/canonical,
favicon, robots/sitemap and absolute preview-image metadata with correct size,
MIME and alt text. Check actual fetched HTML/image; crawler previews cannot
depend on client JavaScript. External platform inspection/submission is subject
to the host's privacy and communication controls.

See [visual details](reference.md) and
[required project adapters](../../docs/adapter-contract.md). FEA remains opt-in
and cannot substitute for fit/print/readability or production qualification.
