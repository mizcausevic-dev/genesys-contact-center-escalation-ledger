from pathlib import Path

sql = Path("sql/contact_center_escalation_contract.sql").read_text(encoding="utf-8").lower()
required = ["genesys_contact_center_escalation", "queue_wait_p95_seconds", "transfer_loop_rate", "negative_sentiment_percent", "posture"]
missing = [token for token in required if token not in sql]
if missing:
    raise SystemExit(f"missing sql contract token(s): {', '.join(missing)}")
print("sql contract ok")

