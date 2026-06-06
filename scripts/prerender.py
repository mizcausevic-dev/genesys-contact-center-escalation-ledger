from __future__ import annotations

import json
from pathlib import Path

from genesys_contact_center_escalation_ledger import build_summary
from genesys_contact_center_escalation_ledger.site import render_site

summary = build_summary(json.loads(Path("fixtures/contact_center_escalation.json").read_text(encoding="utf-8")))
out = Path("site")
out.mkdir(exist_ok=True)
(out / "index.html").write_text(render_site(summary), encoding="utf-8")

