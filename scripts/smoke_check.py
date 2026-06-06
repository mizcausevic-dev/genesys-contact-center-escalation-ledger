from pathlib import Path

html = Path("site/index.html").read_text(encoding="utf-8")
required = [
    "Genesys Contact Center Escalation Ledger",
    "Escalation pressure stays visible",
    "billing-save-desk",
    "claims-status-ivr",
]
missing = [token for token in required if token not in html]
if missing:
    raise SystemExit(f"missing site marker(s): {', '.join(missing)}")
print("smoke ok")

