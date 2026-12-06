---
title: "latency"
---

Latency is a measure of delay used in SLOs, benchmarks, and per-call cost, latency, and correctness reporting, and it can compound across tool chains.

**Type:** Metric  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/a-least-privilege-agent-gateway-enforces-policy-outside-the-execution-path|A least-privilege agent gateway enforces policy outside the execution path]] — "observable SLOs, including latency, denial-rate, teardown, and audit-availability targets"
- [[Source Notes/notes-on-agent-sandbox-egress-control-outbound-allow-listing-blaxel|Notes on: Agent Sandbox Egress Control & Outbound Allow-Listing \| Blaxel]] — "Proxy routing adds latency that compounds across tool chains."
- [[Source Notes/notes-on-how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana|Notes on: How Asana built a custom LLM evaluation framework for AI Teammates • Asana]] — "reports cost, latency, and correctness per call type"
- [[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]] — "at 152ms average latency against 3,200ms"

## Relations

- measures [[Entities/Method/four-stage-pipeline|four-stage pipeline]] — "then grades with a four-stage pipeline (code-run evals, end-to-end benchmarks, roll-up analysis, internal dogfooding) that reports cost, latency, and correctness per call type" ([[Source Notes/notes-on-how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana|Notes on: How Asana built a custom LLM evaluation framework for AI Teammates • Asana]])
- measures [[Entities/Tool/llama-based-judges|Llama-based judges]] — "The evidence comes from Splunk: 3B and 8B Llama-based judges cost $0.02 per million tokens, roughly 125x cheaper than GPT-4o, matching its F1 (0.95 vs 0.94) at 152ms average latency against 3,200ms" ([[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
