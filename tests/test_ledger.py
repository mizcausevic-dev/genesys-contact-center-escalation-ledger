import json
import unittest
from pathlib import Path

from genesys_contact_center_escalation_ledger import build_summary, score_lane


FIXTURE = json.loads(Path("fixtures/contact_center_escalation.json").read_text(encoding="utf-8"))


class GenesysEscalationLedgerTests(unittest.TestCase):
    def test_prioritizes_billing_save_desk(self) -> None:
        summary = build_summary(FIXTURE)
        self.assertEqual(summary.escalation_lanes, 2)
        self.assertEqual(summary.findings[0].lane_id, "billing-save-desk")
        self.assertEqual(summary.interactions_at_risk, 8196)
        self.assertIn("billing save-desk routing", summary.primary_recommendation)

    def test_vip_queue_is_contained(self) -> None:
        finding = score_lane(FIXTURE["lanes"][2])
        self.assertEqual(finding.posture, "contained")
        self.assertLess(finding.score, 45)

    def test_requires_lane(self) -> None:
        with self.assertRaisesRegex(ValueError, "At least one Genesys escalation lane is required."):
            build_summary({"lanes": []})


if __name__ == "__main__":
    unittest.main()
