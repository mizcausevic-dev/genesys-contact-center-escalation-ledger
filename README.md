# genesys-contact-center-escalation-ledger

[![ci](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/ci.yml/badge.svg)](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/ci.yml)
[![pages](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/pages.yml/badge.svg)](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/pages.yml)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](LICENSE)

Genesys Contact Center Escalation Ledger turns queue wait, transfer loops, IVR containment drift, negative sentiment, supervisor delay, and SLA breach pressure into one executive-ready CX escalation surface.

## Why this exists

- Contact-center risk becomes expensive when Genesys routing, IVR containment, quality, and supervisor intervention data are reviewed separately.
- CX leaders need one board-readable view before retention campaigns, service launches, or customer-trust narratives move.
- This repo gives practical Genesys / CX / contact-center proof without using production call data, recordings, transcripts, or credentials.

## Screenshots

![Overview proof](screenshots/01-overview-proof.png)

![Escalation proof](screenshots/02-ledger-proof.png)

## What it includes

- Python scoring model and CLI.
- SQL evidence contract for reviewed queue-risk fields.
- Static GitHub Pages executive surface.
- Synthetic Genesys-style fixture data.
- CI, Pages deploy, smoke checks, screenshots, docs, and security notes.

## Local run

```bash
python -m pip install -e .
python -m unittest discover -s tests
python scripts/run_demo.py
python scripts/check_sql.py
python scripts/prerender.py
python scripts/smoke_check.py
```

## CLI

```bash
genesys-contact-center-escalation-ledger fixtures/contact_center_escalation.json
genesys-contact-center-escalation-ledger fixtures/contact_center_escalation.json --format json
```

## Board question answered

> Where is contact-center escalation pressure building, which queues threaten customer trust, and what intervention should move before the next campaign or service review?

