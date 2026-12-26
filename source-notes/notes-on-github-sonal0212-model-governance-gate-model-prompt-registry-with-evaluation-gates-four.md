---
type: "source-note"
title: "Notes on: GitHub - sonal0212/model-governance-gate: Model/prompt registry with evaluation gates, four-eyes approval, drift monitoring (PSI/KS), rollback and a tamper-evident audit trail."
raw: "github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four"
url: "https://github.com/sonal0212/model-governance-gate"
created_at: "2026-12-26T23:02:00Z"
updated_at: "2026-12-26T23:02:00Z"
---

# Notes on: GitHub - sonal0212/model-governance-gate: Model/prompt registry with evaluation gates, four-eyes approval, drift monitoring (PSI/KS), rollback and a tamper-evident audit trail.

- Source: [[github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four]]
- Link: <https://github.com/sonal0212/model-governance-gate>

## What it says

A governance gate for model and prompt changes: every candidate is evaluated on a versioned golden set, compared with production in a paired A/B test, gated by risk-tier policy, approved by two people other than its author, then monitored from a stream of inference events for drift and live performance. Every run and lifecycle change is mirrored to MLflow and mirrored into a hash-chained audit log. The stream monitor consumes inference events in windows of 200 events and flags the model for re-evaluation when drift or accuracy drops below the floor.

## Claims drawn from this source

- **Drift is measured in windows of 200 events.** The monitor consumes a stream of inference events (JSONL file or Kafka) and runs in count-based tumbling windows of 200 events against a fixed reference window. It charts max feature PSI, label PSI, OOV rate, accuracy and p95 latency per window and flags the model for re-evaluation when thresholds are crossed.
- **PSI, not KS, is the effect-size-first drift check.** The design doc notes drift is effect-size first: KS alone only warns because at high volume it flags trivial differences. The monitor applies PSI on input features (length, token count, digit/uppercase ratio), PSI on the output-label mix, and the OOV rate, flagging at >= 0.25 PSI.
- **A/B test uses McNemar, not a z-test.** Paired samples (same cases, two models) use McNemar because only the discordant cases carry information, with a paired bootstrap for the 95% CI; a z-test would ignore pairing.
- **Two regression checks catch different magnitudes.** The A/B test answers whether the difference is real but needs large effects on a 12-20 case golden set; a point-based check (max 2 pts drop for the high tier) catches smaller drops regardless of significance, on identical suite content with matching file hashes.
- **Drift alerts surface as machine-readable flags.** When drift or accuracy drops below the 90% floor, the model is flagged for re-evaluation, shown in the CLI list and as the MLflow version tag mgg.needs_reevaluation=true, and can be rolled back to the prior production version with a reason and an audit-chain entry.
- **Governance actions land in a hash-chained audit log.** Every gate, approval and rollback is mirrored into a tamper-evident, hash-chained audit chain verified by mgg audit-verify (39 entries verified in the walkthrough).
