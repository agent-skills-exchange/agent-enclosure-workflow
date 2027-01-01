"""Offline package tests, not CAD, geometric or authority verification."""

import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
NAMES = {
    "enclosure-product-loop", "enclosure-cad", "dfm-assembly",
    "enclosure-verify", "design-share-3d",
    "3d-printing", "bambu-h2c", "removable-lateral-bracing",
}
PHASES = {
    "enclosure-product-loop": {"enclosure-cad", "dfm-assembly", "enclosure-verify", "design-share-3d"},
    "enclosure-cad": {"enclosure-product-loop", "dfm-assembly", "enclosure-verify"},
    "dfm-assembly": {"enclosure-cad", "enclosure-verify"},
    "enclosure-verify": {"enclosure-product-loop", "design-share-3d"},
    "design-share-3d": {"enclosure-cad", "enclosure-verify"},
}
GATES = {
    "spec-fit", "dual-source-position", "handedness", "fit-registration",
    "no-interpenetrate", "passage-wall-clamp", "io-apertures-flush",
    "mesh-integrity", "structural-rigidity", "image-packs", "readable-marks",
    "inspect-visual", "export-orientation", "portal-smoke", "coupon-physical",
    "pre-print", "iterate-package", "production-handoff",
}
PRIVATE = re.compile(
    r"/home/|/data_drive/|file://|192\.168\.|"
    r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|"
    r"day-ungate|\.cursor-secrets|\.skillspector-baseline",
    re.I,
)


def load_json(path):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError(f"duplicate JSON key {key}")
            value[key] = item
        return value
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def confined(root, source, relative):
    if not relative or Path(relative).is_absolute():
        raise ValueError("empty or absolute reference")
    path = (source.parent / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"missing or unconfined reference: {relative}")
    return path


def validate(root):
    root = root.resolve()
    for path in root.rglob("*"):
        if ".git" in path.relative_to(root).parts:
            continue
        if path.is_symlink():
            raise ValueError("symlinks are not portable package sources")
        if path.name.startswith(".skillspector-baseline") or path.name == "hansei.md":
            raise ValueError("private baseline/history in package")
        inspect = path.suffix in {".md", ".json", ".yml"} or (
            path.suffix == '.py' and path.is_relative_to(root/'skills'))
        if path.is_file() and inspect:
            content = path.read_text(encoding="utf-8")
            if PRIVATE.search(content):
                raise ValueError("private source marker in package")
            if path.suffix == ".md":
                for target in re.findall(r"\]\(([^)]+)\)", content):
                    if "://" in target:
                        raise ValueError("external link needs explicit pinned dependency review")
                    confined(root, path, target.split("#", 1)[0])
    index = load_json(root / "dependencies.json")
    if set(index["skills"]) != NAMES:
        raise ValueError("unexpected collection owners")
    actual = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
    if actual != NAMES:
        raise ValueError("missing or duplicate skill owner")
    all_entries = list(root.rglob("SKILL.md"))
    if len(all_entries) != len(NAMES):
        raise ValueError("extra discoverable skill")
    for name in sorted(NAMES):
        skill = root / "skills" / name / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\n---\n" not in text[4:]:
            raise ValueError("missing frontmatter")
        header = text.split("---", 2)[1]
        if re.search(r"^name: (.+)$", header, re.M).group(1) != name:
            raise ValueError("name/path mismatch")
        if "disable-model-invocation: true" not in header:
            raise ValueError("unintended activation change")
        if "agent-skills-exchange-dependencies: dependencies.json" not in header:
            raise ValueError("dependency manifest not declared")
        manifest_path = confined(root, root / "dependencies.json", index["skills"][name]["manifest"])
        if manifest_path != skill.parent / "dependencies.json":
            raise ValueError("manifest owner mismatch")
        manifest = load_json(manifest_path)
        features = ["guidance", "inventory-validation"] if name == "3d-printing" else ["guidance"]
        if manifest["schema_version"] != 1 or manifest["features"] != features:
            raise ValueError("unsupported runtime claim")
        for key in ("hosts", "skills", "network", "credentials", "lockfiles"):
            if manifest[key]:
                raise ValueError("unreviewed execution dependency")
        if name == '3d-printing':
            software = manifest['software']
            if (len(software) != 1 or software[0]['id'] != 'python' or
                    software[0]['kind'] != 'runtime' or
                    software[0]['version'] != {'scheme': 'pep440', 'constraint': '>=3.11'} or
                    software[0]['applies_to'] != ['inventory-validation']):
                raise ValueError('Unexpected helper dependency')
        elif manifest['software']:
            raise ValueError('Unreviewed execution dependency')
        if name not in PHASES:
            continue  # Only the existing five enclosure phases have phase contracts.
        project_path = skill.parent / "project-contract.json"
        project = load_json(project_path)
        if project["project_adapter_contract"]["bundled"] is not False:
            raise ValueError("unbundled checker advertised as bundled")
        for target in project["references"]:
            confined(root, project_path, target)
        adapter = project["project_adapter_contract"]
        confined(root, project_path, adapter["path"])
        if "blocks" not in adapter["required_for"]:
            raise ValueError("missing fail-closed adapter requirement")
        if {item["name"] for item in project["phase_links"]} != PHASES[name]:
            raise ValueError("changed procedural phase relationships")
        for sibling in project["phase_links"]:
            target = confined(root, project_path, sibling["path"])
            if sibling["name"] not in NAMES or target.parent.name != sibling["name"]:
                raise ValueError("wrong sibling owner")
            if sibling["source"] != "same-repository":
                raise ValueError("unpinned external skill")
            if sibling["applies_to"] != ["guidance"] or sibling["activation"] != "only when the linked phase is needed":
                raise ValueError("changed phase activation")
    matrix = (root / "skills/enclosure-verify/reference.md").read_text()
    rows = set(re.findall(r"^\| ([a-z][a-z-]*) \|", matrix, re.M))
    if rows != GATES:
        raise ValueError("required gate matrix changed")
    return len(NAMES)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "package"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.addCleanup(self.tmp.cleanup)

    def mutate(self, path, before, after):
        target = self.root / path
        content = target.read_text()
        self.assertIn(before, content)
        target.write_text(content.replace(before, after))

    def test_complete_package(self):
        self.assertEqual(validate(self.root), 8)

    def test_serviceable_joint_evidence_and_limits(self):
        text = ' '.join((self.root / "skills/dfm-assembly/serviceable-joints.md").read_text().split())
        for phrase in (
            "Separate support, retention and release",
            "A locator alone does not resist separation",
            "the complete path from connector/housing through PCB edges/supports into the base",
            "A clear sweep alone proves no retention",
            "independent of the aperture formula",
            "NOT TESTED, not PASS",
            "Printed PLA fit is not production-resin fatigue or mould-release evidence",
            "does not authorise design changes, manufacturing or printing",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_cad_handoff_distinguishes_completeness_render_and_fit(self):
        text = ' '.join((self.root / "skills/enclosure-cad/cad-handoff.md").read_text().split())
        for phrase in (
            "the PCB substrate exactly once",
            "extract the actual ZIP into a fresh folder",
            "Check preview and render separately",
            "BOM-to-model reconciliation",
            "A missing component must fail the completeness check",
            "does NOT prove supplier CAD is unavailable",
            "Fail stale or mismatched inputs",
            "none proves the others",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_serviceable_joint_reference_is_required(self):
        (self.root / "skills/dfm-assembly/serviceable-joints.md").unlink()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_cad_handoff_reference_is_required(self):
        (self.root / "skills/enclosure-cad/cad-handoff.md").unlink()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_missing_reference_rejected(self):
        (self.root / "docs/adapter-contract.md").unlink()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_escape_rejected(self):
        self.mutate("skills/enclosure-cad/SKILL.md", "(reference.md)", "(../../../../outside.md)")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_absolute_reference_rejected(self):
        with self.assertRaises(ValueError):
            confined(self.root, self.root / "README.md", "/etc/passwd")

    def test_source_symlink_rejected(self):
        (self.root / "linked").symlink_to(self.root / "README.md")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_extra_owner_rejected(self):
        extra = self.root / "duplicate/SKILL.md"
        extra.parent.mkdir()
        extra.write_text("duplicate")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_frontmatter_name_rejected(self):
        self.mutate("skills/enclosure-cad/SKILL.md", "name: enclosure-cad", "name: wrong-owner")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_private_marker_rejected(self):
        with (self.root / "README.md").open("a") as stream:
            stream.write("\nfile:///private-example\n")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_private_history_rejected(self):
        (self.root / "hansei.md").write_text("private")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_inherited_baseline_rejected(self):
        (self.root / ".skillspector-baseline.yaml").write_text("exceptions: []")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_duplicate_json_rejected(self):
        (self.root / "dependencies.json").write_text('{"skills":{},"skills":{}}')
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_no_unpinned_external_link(self):
        with (self.root / "README.md").open("a") as stream:
            stream.write("\n[dependency](https://example.invalid/main/SKILL.md)\n")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_adapter_cannot_claim_bundled(self):
        self.mutate("skills/enclosure-cad/project-contract.json", '"bundled": false', '"bundled": true')
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_missing_required_gate_rejected(self):
        self.mutate("skills/enclosure-verify/reference.md", "| handedness |", "| omitted |")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_missing_phase_relationship_rejected(self):
        path = self.root / "skills/enclosure-cad/project-contract.json"
        project = load_json(path)
        project["phase_links"].pop()
        path.write_text(json.dumps(project))
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_missing_project_contract_rejected(self):
        (self.root / "skills/enclosure-cad/project-contract.json").unlink()
        with self.assertRaises((ValueError, OSError)):
            validate(self.root)

    def test_mic_network_credentials_not_implicitly_added(self):
        self.mutate("skills/enclosure-cad/dependencies.json", '"network": []', '"network": ["capture"]')
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_preserved_geometry_invariants(self):
        content = (self.root / "skills/enclosure-cad/SKILL.md").read_text()
        for phrase in ("handedness", "mirrored", "interpenetration", "wall", "PLACEHOLDER", "flat/folded"):
            self.assertIn(phrase, content)

    def test_publication_not_authority(self):
        content = (self.root / "skills/design-share-3d/SKILL.md").read_text()
        for phrase in ("live authority", "Neither historical approval", "actual deployed", "privacy"):
            # Privacy can be expressed in the concrete outgoing-pack gate.
            if phrase == "privacy":
                self.assertIn("secrets, private designs, media rights", content)
            else:
                self.assertIn(phrase, content)

    def test_license_and_disclosure(self):
        self.assertIn("Version 3, 29 June 2007", (self.root / "LICENSE").read_text())
        self.assertIn("GPL-3.0-only", (self.root / "README.md").read_text())
        self.assertIn("Assisted-by: Briar", (self.root / "README.md").read_text())

    def test_ci_read_only_pinned(self):
        workflow = (self.root / ".github/workflows/validate.yml").read_text()
        self.assertIn("contents: read", workflow)
        self.assertIn("persist-credentials: false", workflow)
        actions = re.findall(r"uses: (\S+)", workflow)
        self.assertEqual(len(actions), 2)
        for action in actions:
            self.assertRegex(action, r"@([0-9a-f]{40})$")
        self.assertIn("39565f41e7743f64b3216106eabf9f7894aaf215", workflow)
        self.assertIn("scripts/validate-marketplace.py", workflow)
        self.assertNotIn("secrets.", workflow)


if __name__ == "__main__":
    unittest.main()
