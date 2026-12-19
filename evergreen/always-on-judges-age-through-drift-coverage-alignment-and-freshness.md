---
type: "evergreen"
title: "Always-on judges age through drift: coverage, alignment, and freshness"
created_at: "2026-12-19T00:11:14Z"
updated_at: "2026-12-19T00:11:14Z"
inputs: ["notes-on-ai-agent-monitoring-for-heads-of-ai-kpis-drift-as-operational-signal-and-issue-centric", "purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction"]
provenance_urls: ["https://scorable.ai/post/ai-agent-monitoring-for-heads-of-ai", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do purpose-built small evaluators age in production, and what monitoring keeps an always-on judge calibrated to product semantics?"]
---

# Always-on judges age through drift: coverage, alignment, and freshness

Agent synthesis

A small evaluator that scores every transaction ages like a latency budget, not like a launch check: it stays plausible while its calibration quietly moves, and coverage, alignment, and freshness are the three numbers that catch the move.

According to [[notes-on-ai-agent-monitoring-for-heads-of-ai-kpis-drift-as-operational-signal-and-issue-centric|the drift-monitoring source]], an always-on evaluator is a continuous loop of observation, annotation, evaluator generation, and gated deployment against named failure modes with per-dimension calibrated scoring. The three properties that matter are severity-weighted coverage of named failure modes (a high pass rate on a 30 percent covered set is a misleading green light), per-evaluator alignment as Matthews correlation against human labels (a common floor of 0.6 for gating, 0.7 preferred), and freshness, with calibration re-measured within 30 days for critical evaluators and 90 days for the rest.

The [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|purpose-built-small-evaluators note]] supplies the cost mechanism: purpose-built small models score 100 percent of traffic at a fraction of frontier-judge cost, which lets evaluation gate releases instead of auditing reports. The aging comes from [[notes-on-ai-agent-monitoring-for-heads-of-ai-kpis-drift-as-operational-signal-and-issue-centric|the drift source]]: per-dimension score drift, per-failure-mode rate drift, judge alignment drift (a judge-model update flipping an evaluator below the alignment threshold downgrades its gate from blocking to advisory), and dataset coverage drift from new product launches or user segments, each with a runbook and an alert. In the source's example, coverage grew from 30 percent to 82 percent across surfaces in Q4, regression-catch at CI rose from 60 percent to 91 percent, and time-to-catch the median regression fell from 11 days to 18 hours.

The stack that emerges from both: always-on judges pay for coverage, and the drift discipline keeps that coverage honest, so a benchmark-beating build that drifts in production surfaces as a per-dimension alert instead of a quiet pass rate (see: [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|product-specific evals beat generic benchmarks]]). Measure coverage, alignment, and freshness before choosing an eval stack; re-measure alignment on every judge-model or rubric change; page on freshness violations the way you page on latency.

## Where it comes from

- [[notes-on-ai-agent-monitoring-for-heads-of-ai-kpis-drift-as-operational-signal-and-issue-centric|AI Agent Monitoring for Heads of AI: KPIs, Drift as Operational Signal, and Issue-Centric Quality]]

## What this builds on

- [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]
