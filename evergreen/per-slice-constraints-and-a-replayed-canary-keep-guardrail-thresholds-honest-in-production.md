---
type: "evergreen"
title: "Per-slice constraints and a replayed canary keep guardrail thresholds honest in production"
created_at: "2026-12-19T19:11:39Z"
updated_at: "2026-12-19T19:11:39Z"
inputs: ["notes-on-calibrating-guardrail-thresholds-against-over-refusal", "per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production"]
provenance_urls: ["https://qabattle.com/blog/calibrating-guardrail-thresholds-over-refusal", "https://www.uber.com/re/en/blog/securing-ai-agents/", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["After corpus growth re-gates slice recall, how should per-agent guardrail thresholds be re-tuned per tenant or risk tier, and can the same replay loop cover it?"]
---

# Per-slice constraints and a replayed canary keep guardrail thresholds honest in production

Agent synthesis

Per-agent guardrail thresholds hold up in production only when each risk slice carries its own constraint and the candidate policy replays real shadow traffic before it ships. According to [[notes-on-calibrating-guardrail-thresholds-against-over-refusal|the calibration source]], a global cutoff can satisfy aggregate metrics while failing a small severe slice, so per-category, severity, language, and tool-class constraints run alongside deterministic code checks for hard invariants; sweeps print complete confusion counts with denominators, false refusals are grouped by intent, language, and tool request, and only reliably identified, evidence-rich categories earn category-specific scores. A three-zone policy (clear allow, uncertain review, clear restriction) makes uncertainty visible, and the versioned action policy keeps an approver, supported population, exclusions, rollback trigger, and expiry date separate from the score producer. In [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|the per-agent calibration evergreen]], shadow deployment and traffic replay measure false blocks and false allows per agent, personas, intents, and constraints tune one bar per agent, and telemetry feeds the next revision (see: [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|per-agent bar setting is continuous, not a launch-time decision]]). The same loop re-tunes guardrail tiers: shadow scoring discovers current slices and score drift for the guardrail, then the canary gate decides whether the candidate threshold moves, so a threshold re-tuned against corpus and traffic growth is the one that replays and rolls back, not the one set offline alone. The offline sweep stays the measurement discipline, the shadow preview stays the gate, and the two gates together re-tune per tenant or risk tier rather than trusting one aggregate (see: [[notes-on-calibrating-guardrail-thresholds-against-over-refusal|slice constraints beat one global cutoff]]). Validate offline, shadow on policy-eligible traffic, review critical disagreements across the action policy, canary with immediate rollback, and slice results by risk tier instead of trusting one aggregate.

## Where it comes from

- [[notes-on-calibrating-guardrail-thresholds-against-over-refusal|Calibrating Guardrail Thresholds Against Over-Refusal]]

## What this builds on

- [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|Per-agent calibration, not static thresholds, tunes guardrails in production]]
