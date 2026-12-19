---
type: "source-note"
title: "Notes on: AI Agent Monitoring for Heads of AI: KPIs, Drift as Operational Signal, and Issue-Centric Quality"
raw: "ai-agent-monitoring-for-heads-of-ai-kpis-drift-as-operational-signal-and-issue-centric"
url: "https://scorable.ai/post/ai-agent-monitoring-for-heads-of-ai"
created_at: "2026-12-19T00:02:44Z"
updated_at: "2026-12-19T00:02:44Z"
---

# Notes on: AI Agent Monitoring for Heads of AI: KPIs, Drift as Operational Signal, and Issue-Centric Quality

- Source: [[ai-agent-monitoring-for-heads-of-ai-kpis-drift-as-operational-signal-and-issue-centric]]
- Link: <https://scorable.ai/post/ai-agent-monitoring-for-heads-of-ai>

## What it says

Ari Heljakka argues that agent monitoring is a quality-management discipline with four operational properties: issue-centric, production-grounded, drift-aware, and KPI-reported. A Head of AI runs a continuous loop of observation, annotation, evaluator generation, and gated deployment against named failure modes with per-dimension calibrated scoring. The KPI stack centers on severity-weighted coverage, per-evaluator alignment (Matthews correlation against human labels), and freshness (re-measured calibration within 30 days for critical, 90 for the rest). Four drift signals (per-dimension score drift, per-failure-mode rate drift, judge alignment drift on judge-model updates, dataset coverage drift) each trigger alerts, runbooks, and gate downgrades, turning reactive firefighting into compounding quality.

## Claims drawn from this source

- **Agent monitoring is a continuous loop of observation, annotation, evaluator generation, and gated deployment against named failure modes with per-dimension calibrated scoring.** The source defines production-grade agent monitoring as that four-stage loop, with evaluators calibrated against labels from real production traces, not synthetic benchmarks.
- **Semantic failures do not throw errors.** A 200 OK with a hallucinated answer looks identical to a 200 OK with a correct answer in HTTP-level monitoring.
- **Severity-weighted coverage is the leadership KPI, not pass rate.** A high pass rate on a 30%-covered failure-mode set is a misleading green light; coverage of low-impact modes does not count the same as critical ones.
- **Three eval-suite properties: coverage, alignment, freshness.** Alignment is Matthews correlation against a held-out slice with ~0.6 as a common gating floor (0.7+ preferred); freshness means calibration re-measured within 30 days for critical evaluators and 90 days for the rest.
- **Four drift signals each deserve runbooks.** Per-dimension score drift, per-failure-mode rate drift, judge alignment drift on judge-model updates (gates auto-downgrade blocking to advisory), and dataset coverage drift are all treated like latency drift.
- **The issue lifecycle is the engine.** Every issue moves Open, Annotated, Tested, Fixed, Verified; SLOs per state transition keep it from devolving into a backlog, and closing before Verified means the next regression looks new.
- **Before-and-after deltas are the executive currency.** Reports cite absolute numbers like hallucination on policy questions dropping from 2.1% to 0.4% over three releases, coverage growing from 30% to 82%, and time-to-catch dropping from 11 days to 18 hours.
