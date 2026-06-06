# Architecture

The repo is intentionally small and audit-friendly:

- `fixtures/contact_center_escalation.json` is the synthetic source packet.
- `genesys_contact_center_escalation_ledger/ledger.py` scores each queue lane.
- `genesys_contact_center_escalation_ledger/site.py` renders the static public surface.
- `sql/contact_center_escalation_contract.sql` documents the reviewed evidence fields.
- `scripts/prerender.py` writes `site/index.html` for GitHub Pages.

The model never needs real Genesys exports, recordings, transcripts, customer identifiers, or credentials.

