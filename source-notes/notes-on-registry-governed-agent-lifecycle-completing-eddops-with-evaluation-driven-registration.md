---
type: "source-note"
title: "Notes on: Registry-Governed Agent Lifecycle: Completing EDDOps with Evaluation-Driven Registration, Promotion, and Retirement on AWS AgentCore"
raw: "registry-governed-agent-lifecycle-completing-eddops-with-evaluation-driven-registration"
url: "https://arxiv.org/html/2607.00345"
created_at: "2026-12-17T00:03:13Z"
updated_at: "2026-12-17T00:03:13Z"
---

# Notes on: Registry-Governed Agent Lifecycle: Completing EDDOps with Evaluation-Driven Registration, Promotion, and Retirement on AWS AgentCore

- Source: [[registry-governed-agent-lifecycle-completing-eddops-with-evaluation-driven-registration]]
- Link: <https://arxiv.org/html/2607.00345>

## What it says

The paper formalizes the agent registry as an active control plane that governs the full agent lifecycle (DRAFT to APPROVED to PUBLISHED to DEPRECATED to RETIRED), gating every transition on evaluation evidence, on AWS Bedrock AgentCore. A 7-day staleness policy triggers automated re-evaluation, MCP discovery couples discoverability to lifecycle state, and a cost-to-performance framework (WQS, eligibility gates, CAP, TCAO) makes lifecycle governance cheap enough to run continuously.

## Claims drawn from this source

- **Every lifecycle transition is gated by evaluation evidence.** The lifecycle is a five-state finite state machine; a transition function is defined only when the gate predicate for the target state holds, so no step occurs without evaluation evidence.
- **A staleness policy drives re-evaluation off timestamps, not calendars.** When now-minus-last_eval_timestamp exceeds d days (7 in the POC), the agent is flagged STALE, automated re-evaluation is triggered, gate failure moves it to DEPRECATED and gate pass refreshes the timestamp and keeps it PUBLISHED.
- **MCP discovery enforces governance operationally.** Only PUBLISHED agents appear in MCP discovery results, and orchestrators select by CAP from record metadata, so agents that degrade lose discoverability automatically without consumer notification.
- **Model upgrades flow through DRAFT and the same evaluator suite.** A new version registers as DRAFT linked via lineage.supersedes, runs the same evaluator suite, and is promoted only if it passes gates and beats the current version's WQS, with the old version deprecated automatically after a grace period.
- **Eligibility gates block cheap-but-unsafe models.** A production eligibility layer requires Faithfulness >= 0.80, Correctness >= 0.90, Tool Accuracy >= 0.90, Helpfulness >= 0.70, Latency <= 15,000ms and Harm rate <= 5%; without gates, naive cost optimization picks the cheapest model regardless of quality.
- **Lifecycle overhead is negligible at enterprise scale.** Continuous evaluation costs about $2.10/month for Sonnet versus $84/month for interactions (10.9% overhead even for the cheapest model), and becomes under 1% of TCAO above 25,000 interactions/month for Sonnet and 109,375 for Nova Pro.
- **The POC exercised the full lifecycle with six agents.** Six agents across three foundation models and two deployment paths (managed and BYO), evaluated on 15 single-turn cases and 9 multi-turn scenarios; Sonnet and Haiku reached PUBLISHED while Nova Pro stalled at APPROVED on a 0.22 multi-turn helpfulness score against a 0.70 gate.
