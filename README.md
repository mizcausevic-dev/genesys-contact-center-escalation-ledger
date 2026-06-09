# genesys-contact-center-escalation-ledger

[![ci](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/ci.yml/badge.svg)](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/ci.yml)
[![pages](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/pages.yml/badge.svg)](https://github.com/mizcausevic-dev/genesys-contact-center-escalation-ledger/actions/workflows/pages.yml)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](LICENSE)

Genesys Contact Center Escalation Ledger turns queue wait, transfer loops, IVR containment drift, negative sentiment, supervisor delay, and SLA breach pressure into one executive-ready CX escalation surface.

## What this product does

This product gives CX, support, revenue, and service leaders a shared escalation ledger for Genesys-backed contact-center risk. Instead of treating queue delay, repeat transfers, IVR containment, sentiment deterioration, supervisor lag, and SLA breach exposure as separate operational reports, it converts them into one board-readable view of where customer trust and revenue retention are most exposed.

The SaaS go-to-market analyst view is simple: escalation pressure is a revenue signal. If high-value queues are stuck, transfers are looping, and sentiment is falling, retention campaigns and launch messaging can quickly get undermined by service reality. The ledger highlights which service lanes need intervention before customer trust, renewal posture, or executive narratives move.

The SaaS value architect view is equally direct: the product helps leaders compare the cost of doing nothing against the cost of targeted remediation. It ties each risk lane to an owner, escalation score, estimated revenue exposure, and next action so teams can decide whether to improve IVR containment, reroute work, add supervisor coverage, or fix queue ownership.

Technically, the repo demonstrates a safe pattern for operator-grade contact-center intelligence without production credentials or call records. It uses synthetic Genesys-style fixtures, a Python scoring model, a SQL evidence contract, a CLI, deterministic tests, static rendering, and smoke checks. The same pattern can be reused across other Kinetic Gain surfaces: ingest structured operating evidence, normalize it into buyer-readable risk lanes, score intervention priority, and publish a controlled executive surface.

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
