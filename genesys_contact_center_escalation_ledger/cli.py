from __future__ import annotations

import argparse
import json
from pathlib import Path

from .ledger import build_summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Score Genesys contact-center escalation posture.")
    parser.add_argument("fixture", type=Path)
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()
    summary = build_summary(json.loads(args.fixture.read_text(encoding="utf-8")))
    if args.format == "json":
        print(json.dumps(summary, default=lambda obj: obj.__dict__, indent=2))
        return
    print(f"estate={summary.estate}")
    print(f"score={summary.aggregate_score}")
    print(f"escalation={summary.escalation_lanes}")
    print(f"interactions_at_risk={summary.interactions_at_risk}")
    print(f"recommendation={summary.primary_recommendation}")


if __name__ == "__main__":
    main()

