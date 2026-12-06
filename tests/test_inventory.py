"""Synthetic inventory validation, not live stock or printer qualification."""
import contextlib
import copy
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/'skills/3d-printing'
SPEC = importlib.util.spec_from_file_location('registry', SKILL/'scripts/validate_registry.py')
REGISTRY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REGISTRY)


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL/'fixtures/registry.json').read_text())

    def valid(self):
        return REGISTRY.validate(self.data, 'examplePrinter')

    def reject(self):
        with self.assertRaises((ValueError, TypeError)):
            self.valid()

    def test_synthetic_valid_unchanged(self):
        before = copy.deepcopy(self.data)
        self.assertEqual(self.valid(), {'unique_skus': 1, 'spools': 1})
        self.assertEqual(self.data, before)

    def test_version_integer_not_bool_or_string(self):
        for value in (True, '2', 1):
            self.data['version'] = value
            self.reject()

    def test_quantity_positive_integer_not_bool(self):
        for value in (True, 0, -1, 1.5, '1'):
            self.data['owned'][0]['quantity'] = value
            self.reject()

    def test_default_quantity(self):
        del self.data['owned'][0]['quantity']
        self.assertEqual(self.valid()['spools'], 1)

    def test_duplicate_owned_rejected(self):
        self.data['owned'].append(copy.deepcopy(self.data['owned'][0]))
        self.reject()

    def test_unknown_status_or_availability(self):
        self.data['owned'][0]['status'] = 'guessed'
        self.reject()
        self.data['owned'][0]['status'] = 'loaded'
        self.data['owned'][0]['available'] = 1
        self.reject()

    def test_unknown_loaded(self):
        self.data['inventorySummary']['examplePrinter']['ams'][0]['name'] = 'Missing'
        self.reject()

    def test_external_checked(self):
        self.data['inventorySummary']['examplePrinter']['external'] = {'name': 'Missing'}
        self.reject()

    def test_loaded_unavailable(self):
        self.data['owned'][0]['available'] = False
        self.reject()

    def test_loaded_not_marked_loaded(self):
        self.data['owned'][0]['status'] = 'boxed'
        self.reject()

    def test_missing_selected_key(self):
        with self.assertRaises(ValueError):
            REGISTRY.validate(self.data, 'misspelt-key')

    def test_totals_and_boolean_totals(self):
        for value in (2, True, 1.0):
            self.data['inventorySummary']['spoolCountKnown'] = value
            self.reject()

    def test_unknown_project_stock(self):
        self.data['projectColourMaps'][0]['colours'][0]['ownedBest'] = 'Missing'
        self.reject()

    def test_duplicate_project_id(self):
        self.data['projectColourMaps'].append(copy.deepcopy(self.data['projectColourMaps'][0]))
        self.reject()

    def test_malformed_nested_types(self):
        for field in ('owned', 'inventorySummary', 'projectColourMaps'):
            before = self.data[field]
            self.data[field] = None
            self.reject()
            self.data[field] = before

    def test_blank_labels(self):
        self.data['updated'] = '  '
        self.reject()

    def test_empty_available_rejected(self):
        self.data['inventorySummary']['examplePrinter']['ams'] = []
        self.data['owned'][0]['status'] = 'empty'
        self.reject()

    def test_duplicate_json_and_nonfinite(self):
        for text in ('{"owned":[],"owned":[]}', '{"x":NaN}'):
            with self.assertRaises(ValueError):
                json.loads(text, object_pairs_hook=REGISTRY.unique, parse_constant=REGISTRY.constant)

    def test_explicit_cli_unchanged_input(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'synthetic.json'
            path.write_text(json.dumps(self.data))
            before = path.read_bytes()
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(REGISTRY.main(['--input', str(path), '--loaded-key', 'examplePrinter']), 0)
            self.assertEqual(path.read_bytes(), before)

    def test_missing_input_error(self):
        with tempfile.TemporaryDirectory() as temp:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(REGISTRY.main(['--input', str(Path(temp)/'missing'), '--loaded-key', 'examplePrinter']), 1)
