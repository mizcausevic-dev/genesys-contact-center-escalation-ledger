from __future__ import annotations

import json
from pathlib import Path

from genesys_contact_center_escalation_ledger import build_summary

summary = build_summary(json.loads(Path("fixtures/contact_center_escalation.json").read_text(encoding="utf-8")))
print(f"estate={summary.estate}")
print(f"score={summary.aggregate_score}")
print(f"escalation={summary.escalation_lanes}")
print(f"interactions_at_risk={summary.interactions_at_risk}")
print(f"recommendation={summary.primary_recommendation}")

