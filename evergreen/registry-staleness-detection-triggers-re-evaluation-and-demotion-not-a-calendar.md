---
type: "evergreen"
title: "Registry staleness detection triggers re-evaluation and demotion, not a calendar"
created_at: "2026-12-17T00:11:09Z"
updated_at: "2026-12-17T00:11:09Z"
inputs: ["notes-on-registry-governed-agent-lifecycle-completing-eddops-with-evaluation-driven-registration", "eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier"]
provenance_urls: ["https://arxiv.org/html/2607.00345", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How fast does an eval-driven routing decision layer go stale after a model swap or workload shift, and what should trigger re-evaluation?"]
---

# Registry staleness detection triggers re-evaluation and demotion, not a calendar

Agent synthesis

Agent lifecycle goes stale on the registry's clock, not the calendar's: an agent in PUBLISHED state that ages past its staleness bound gets flagged STALE, re-evaluated automatically, and moved to DEPRECATED if the gates fail. The mechanism comes from [[notes-on-registry-governed-agent-lifecycle-completing-eddops-with-evaluation-driven-registration|the lifecycle source]]: when now minus the last-eval timestamp exceeds d days, the registry flags the agent STALE, triggers automated re-evaluation, and on gate failure transitions the agent to DEPRECATED while a pass refreshes the timestamp and keeps it PUBLISHED.

In the proof-of-concept, that 7-day window was validated by backdating timestamps and confirming the flag. Enforcement is operational rather than advisory, because only PUBLISHED agents appear in MCP discovery results: a degraded agent loses its consumers the moment it deprecates. The routing discipline from [[eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|the routing note]] decides which model serves a task at any moment; the staleness policy decides when that decision is stale enough to re-run, and the registry is the source of truth for both. Governance cost stays negligible: about $2.10 per month of evaluation overhead against $84 per month of Sonnet interactions, 2.5% and under 11% even for the cheapest model, and under 1% of total cost above 25,000 interactions per month for Sonnet and 109,375 for Nova Pro.

Model version upgrades flow through the same loop: a new version registers as DRAFT, linked to the incumbent by lineage, runs the same evaluator suite, and promotes only if it passes the gates and beats the incumbent's weighted quality score, with the old version deprecated automatically after a grace period instead of by a remembered manual step. Set the bound d from the workload's drift rate, keep last-eval timestamps as first-class registry metadata, and let staleness detection trigger re-evaluation instead of a scheduled calendar re-check. (see: [[eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|eval-driven routing keeps agents on the cost-accuracy frontier]])

## Where it comes from

- [[notes-on-registry-governed-agent-lifecycle-completing-eddops-with-evaluation-driven-registration|Registry-Governed Agent Lifecycle: Completing EDDOps with Evaluation-Driven Registration, Promotion, and Retirement on AWS AgentCore]]

## What this builds on

- [[eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|Eval-driven model routing keeps agents on the cost-accuracy frontier]]
