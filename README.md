# Agent enclosure workflow

Eight optional, independently loadable engineering skills for taking measured
hardware through enclosure design, assembly, verification and reviewable sharing.
Install the complete repository at an immutable commit; do not copy a single
skill directory without its declared sibling/reference dependencies.
The five enclosure phases retain required relationships and project adapter
evidence in their linked `project-contract.json`. These local phase links do not create circular
package-install dependencies; only the applicable phase should be loaded, and
its mandatory checks still apply.

CI validates the marketplace manifests using a separate pinned checkout of
`agent-skills-exchange/briar-harness` at
`39565f41e7743f64b3216106eabf9f7894aaf215` (GPL-3.0-or-later).
Run `python3 -I scripts/validate-marketplace.py ../marketplace-validation`
with that checkout alongside this collection. The adapter verifies the imported
code/schema hashes before use; upstream code and skills are not copied.

| Skill | Responsibility |
| --- | --- |
| [enclosure-product-loop](skills/enclosure-product-loop/SKILL.md) | Phase order and evidence handoffs |
| [enclosure-cad](skills/enclosure-cad/SKILL.md) | Shell geometry around registered hardware |
| [dfm-assembly](skills/dfm-assembly/SKILL.md) | Assembly, connector access and repair |
| [enclosure-verify](skills/enclosure-verify/SKILL.md) | Required verification evidence and stopping conditions |
| [design-share-3d](skills/design-share-3d/SKILL.md) | Consistent visual review and authorised sharing |
| [3d-printing](skills/3d-printing/SKILL.md) | Actual material/inventory, offline slice checks and fit coupons |
| [bambu-h2c](skills/bambu-h2c/SKILL.md) | Studio/native-project verification, not device access |
| [removable-lateral-bracing](skills/removable-lateral-bracing/SKILL.md) | Progressive temporary restraint and physical removal checks |

This package ships procedure, reference contracts and packaging tests, not CAD
models, geometric validators, a renderer, a portal or authority to publish/print.
Project-specific automated checks remain required where specified; their absence
blocks the relevant milestone. The [adapter contract](docs/adapter-contract.md)
names those obligations and distinguishes absent implementation from passing
evidence. Installing these skills does not run or implement the checks.

An optional explicit-JSON inventory validator is bundled with3d-printing, with
synthetic fixtures/tests. It neither qualifies physical inventory nor reads the
private YAML registry. Original host inventory, native-project builders, printer
credentials/provisioning, local installation and project artwork/history remain
private. No printer connector, device mode change or print operation is activated.
See [source boundary](MIGRATION.md).

Read-only use needs no network, credentials or runtime beyond a Markdown reader.
Packaging tests use Python3.11+ standard library:
`python3 -I -m unittest discover -s tests -v`.
No real CAD/rendering, publishing, printing or headless-host support is established
by those tests. Keep actual designs, account policies, artwork, host choices and
project-specific helper implementations in the project's recoverable custody.

GPL-3.0-only. First-party public extraction; no upstream skill implementation is
vendored and no private source history is imported. Assisted-by: Briar.
