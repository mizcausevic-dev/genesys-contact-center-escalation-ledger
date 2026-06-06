create or replace view analytics.genesys_contact_center_escalation as
select
  lane_id,
  queue,
  interactions,
  queue_wait_p95_seconds,
  transfer_loop_rate,
  negative_sentiment_percent,
  ivr_containment_drop,
  supervisor_delay_minutes,
  sla_breach_percent,
  owner,
  next_action,
  case
    when escalation_score >= 70 then 'escalate'
    when escalation_score >= 45 then 'watch'
    else 'contained'
  end as posture
from analytics.genesys_queue_evidence;

