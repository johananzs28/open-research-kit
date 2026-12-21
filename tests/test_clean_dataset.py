import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.clean_dataset import clean_csv, normalize_header


class CleanDatasetTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.source = root / "raw.csv"
        self.output = root / "cleaned.csv"
        self.report = root / "audit.json"

    def test_normalize_header(self):
        self.assertEqual(normalize_header("  Sample   ID "), "sample_id")

    def test_deduplicate_whole_rows_in_input_order(self):
        self.source.write_text(
            "Item ID,Label\n2,Blue\n1,Red\n2,Blue\n2,Green\n", encoding="utf-8"
        )
        report = clean_csv(self.source, self.output, None)
        self.assertEqual(report["duplicates_removed"], 1)
        with self.output.open(encoding="utf-8", newline="") as stream:
            self.assertEqual(
                list(csv.reader(stream)),
                [["item_id", "label"], ["2", "Blue"], ["1", "Red"], ["2", "Green"]],
            )

    def test_missing_counts_include_blank_cells_on_duplicate_input_rows(self):
        self.source.write_text(
            "Item,Unit Price,Note\nA,,ok\nB,0,   \nA,,ok\n", encoding="utf-8"
        )
        report = clean_csv(self.source, self.output, None)
        self.assertEqual(
            report["missing_values_by_column"], {"item": 0, "unit_price": 2, "note": 1}
        )

    def test_cli_writes_the_same_report_it_prints(self):
        self.source.write_text("Item,Qty\nTea,2\nTea,2\nCoffee,\n", encoding="utf-8")
        script = Path(__file__).resolve().parents[1] / "scripts" / "clean_dataset.py"
        result = subprocess.run(
            [sys.executable, script, self.source, "--output", self.output, "--report", self.report],
            check=True,
            capture_output=True,
        )
        saved = json.loads(self.report.read_text(encoding="utf-8"))
        self.assertEqual(saved, json.loads(result.stdout))
        self.assertEqual(saved["total_input_rows"], 3)
        self.assertEqual(saved["duplicates_removed"], 1)
        self.assertEqual(saved["total_output_rows"], 2)
        self.assertEqual(saved["missing_values_by_column"], {"item": 0, "qty": 1})

    def test_empty_input_has_no_header_and_produces_no_files(self):
        self.source.write_text("", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "header"):
            clean_csv(self.source, self.output, self.report)
        self.assertFalse(self.output.exists())
        self.assertFalse(self.report.exists())
