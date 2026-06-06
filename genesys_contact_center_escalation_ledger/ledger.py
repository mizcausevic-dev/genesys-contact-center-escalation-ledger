from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EscalationFinding:
    lane_id: str
    queue: str
    score: float
    posture: str
    interactions_at_risk: int
    owner: str
    next_action: str


@dataclass(frozen=True)
class EscalationSummary:
    estate: str
    aggregate_score: float
    escalation_lanes: int
    interactions_at_risk: int
    primary_recommendation: str
    findings: list[EscalationFinding]


def _num(lane: dict[str, Any], key: str) -> float:
    try:
        return float(lane[key])
    except KeyError as exc:
        raise ValueError(f"Missing required lane field: {key}") from exc


def score_lane(lane: dict[str, Any]) -> EscalationFinding:
    wait = min(_num(lane, "queue_wait_p95_seconds") / 300, 2.5) * 18
    transfer = _num(lane, "transfer_loop_rate") * 1.75
    sentiment = _num(lane, "negative_sentiment_percent") * 1.15
    containment = _num(lane, "ivr_containment_drop") * 2.1
    supervisor = _num(lane, "supervisor_delay_minutes") * 1.25
    sla = _num(lane, "sla_breach_percent") * 1.45
    score = round(min(100.0, wait + transfer + sentiment + containment + supervisor + sla), 2)
    posture = "escalate" if score >= 70 else "watch" if score >= 45 else "contained"
    interactions_at_risk = int(round(_num(lane, "interactions") * (_num(lane, "sla_breach_percent") / 100)))
    return EscalationFinding(
        lane_id=str(lane["lane_id"]),
        queue=str(lane["queue"]),
        score=score,
        posture=posture,
        interactions_at_risk=interactions_at_risk,
        owner=str(lane["owner"]),
        next_action=str(lane["next_action"]),
    )


def build_summary(payload: dict[str, Any]) -> EscalationSummary:
    lanes = payload.get("lanes") or []
    if not lanes:
        raise ValueError("At least one Genesys escalation lane is required.")
    findings = sorted((score_lane(lane) for lane in lanes), key=lambda item: item.score, reverse=True)
    aggregate = round(sum(item.score for item in findings) / len(findings), 2)
    escalation_lanes = sum(1 for item in findings if item.posture == "escalate")
    interactions_at_risk = sum(item.interactions_at_risk for item in findings)
    primary = f"{findings[0].lane_id}: {findings[0].next_action}"
    return EscalationSummary(
        estate=str(payload.get("estate", "Genesys contact-center estate")),
        aggregate_score=aggregate,
        escalation_lanes=escalation_lanes,
        interactions_at_risk=interactions_at_risk,
        primary_recommendation=primary,
        findings=findings,
    )

