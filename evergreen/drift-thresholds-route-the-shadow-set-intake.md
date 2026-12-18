---
type: "evergreen"
title: "Drift thresholds route the shadow-set intake"
created_at: "2026-12-18T05:13:19Z"
updated_at: "2026-12-18T05:13:19Z"
inputs: ["notes-on-agent-benchmark-leaderboard-2026-agentbench-swe-bench-gaia", "weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest"]
provenance_urls: ["https://benchmarkingagents.com/for-production-monitoring/", "https://www.kunalganglani.com/blog/ai-engineering-evals-gates", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do drift-signal thresholds route the shadow-set intake, and how fast do slices go stale in practice?"]
---

# Drift thresholds route the shadow-set intake

Agent synthesis

Drift thresholds route the shadow-set intake; the calendar says when to look, the thresholds say when to act. In [[notes-on-agent-benchmark-leaderboard-2026-agentbench-swe-bench-gaia|the monitoring source]], input drift fires when the cosine distance between rolling 7-day embedding centroids exceeds 0.05-0.10, output drift fires from 20-50 fixed canary prompts run weekly with response length, refusal rate, and LLM-judge score tracked, and quality regression fires on a 5% relative drop in mean faithfulness against the previous 7 days. That turns the four drift signals in [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|the cadence evergreen]] from a trigger list into a routed loop: intake fires on channel-specific thresholds, not on the weekly intake date.

That sampling math is the leverage. Judging every call at 100,000 daily requests and $0.002 per judge call costs $200 a day, roughly $73,000 a year, for one feature, so a small sample gets weighted toward high-signal events: 10-20% for premium users, 100% for error signals, the top-10% cost-heavy calls, and 5-10% for new features in the first week, then steady state. A well-weighted 2% sample out-signals a random 5% sample. Canary replay separates model-side change from input-side change, and centroid cosine separates the reverse: the first says the same prompts now return different outputs, the second says the questions changed. That keeps the recall loop tidy (see: [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|the shadow set rots on a cadence, the four signals keep it honest]]).

Wire the four signals into one alert stream with per-channel thresholds and run the weighted 2% sample with the canary set weekly, before any calendar date becomes the only trigger. That leaves the gold set free to keep its job of regression deltas while the shadow set watches the traffic.

## Where it comes from

- [[notes-on-agent-benchmark-leaderboard-2026-agentbench-swe-bench-gaia|Agent Benchmark Leaderboard 2026: AgentBench, SWE-bench, GAIA]]

## What this builds on

- [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|Weekly intake, monthly promotion, quarterly re-balance keep eval sets honest]]
