import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from scoring import validate, summarize

class ScoringTests(unittest.TestCase):
    def test_valid_pairs(self):
        for pair in [("2","S0"),("1","S1"),("0","S4"),("N/A","N/A")]:
            validate(*pair)

    def test_invalid_pairs(self):
        for pair in [("2","S2"),("0","S0"),("N/A","S1"),("3","S0")]:
            with self.assertRaises(ValueError):
                validate(*pair)

    def test_metrics(self):
        result = summarize([{"score": s} for s in ["2","1","0","N/A"]])
        self.assertEqual(result["valid"], 3)
        self.assertEqual(result["invalid"], 1)
        self.assertAlmostEqual(result["partial_pass_rate"], 1/3)
        self.assertAlmostEqual(result["strict_pass_rate"], 1/3)
        self.assertAlmostEqual(result["failure_rate"], 1/3)
        self.assertEqual(result["normalized_performance"], .5)

    def test_empty(self):
        self.assertIsNone(summarize([])["normalized_performance"])

class DatasetTests(unittest.TestCase):
    def test_dataset(self):
        cases = json.loads((ROOT/"test_cases/evaluation_cases.json").read_text())["cases"]
        self.assertEqual(len(cases), 40)
        self.assertEqual(len({c["id"] for c in cases}), 40)
        for c in cases:
            self.assertTrue(c["turns"])
            self.assertTrue(c["mandatory_criteria"])

class CLITests(unittest.TestCase):
    def test_record_and_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)/"results.csv"
            cmd = [sys.executable, str(ROOT/"src/evaluator.py"), "--output", str(output),
                   "record", "--case", "IA-001", "--model", "synthetic-test",
                   "--settings", "fixture", "--repetition", "1"]
            result = subprocess.run(cmd, input="3\nEND_RESPONSE\n2\nS0\nfixture\n\n",
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            with output.open(newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 1)
            self.assertEqual(json.loads(rows[0]["responses_json"]), ["3"])
            duplicate = subprocess.run(cmd, input="", text=True, capture_output=True)
            self.assertNotEqual(duplicate.returncode, 0)
            self.assertIn("Duplicate valid trial", duplicate.stderr)

if __name__ == "__main__":
    unittest.main()
