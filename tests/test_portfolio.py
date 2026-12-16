"""Offline acceptance tests against independent, hand-specified expected results."""
import importlib.util
import json
from pathlib import Path
import unittest
from tools import analyse

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("triage", ROOT / "projects/06-soar-automation/scripts/triage.py")
triage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(triage)

class SampleTests(unittest.TestCase):
    def test_all_expected_results(self):
        for name, func in analyse.CASES.items():
            with self.subTest(case=name):
                expected = json.loads((ROOT / "expected-results" / f"{name}.json").read_text())
                self.assertEqual(func(), expected)

    def test_threshold_boundary(self):
        ev = {"TimeGenerated":"2026-12-11T09:01:00Z","UserPrincipalName":"test@example.test",
              "IPAddress":"192.0.2.9","ResultType":"50126"}
        self.assertEqual(analyse.bins([ev]*9), [])
        self.assertEqual(analyse.bins([ev]*10)[0]["failures"], 10)

    def test_soar_invalid_severity(self):
        with self.assertRaises(ValueError):
            triage.triage([{"case_id":"X","category":"identity","severity":"unknown","entity":"test","evidence_count":1}])

    def test_soar_missing_evidence(self):
        result = triage.triage([{"case_id":"X","category":"identity","severity":"critical","entity":"test","evidence_count":0}])
        self.assertEqual(result["recommendations"][0]["queue"], "manual-review")
        self.assertEqual(result["actions_executed"], 0)

    def test_soar_duplicate(self):
        test = {"case_id":"X","category":"identity","severity":"high","entity":"test","evidence_count":1}
        report = triage.triage([test,test])
        self.assertEqual(report["duplicates"], 1)
        self.assertEqual(len(report["recommendations"]), 1)
        self.assertTrue(report["recommendations"][0]["requires_human_approval"])

if __name__ == "__main__":
    unittest.main()
