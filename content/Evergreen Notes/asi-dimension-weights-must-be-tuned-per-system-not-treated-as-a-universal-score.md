---
type: "evergreen"
title: "ASI dimension weights must be tuned per system, not treated as a universal score"
created_at: "2026-12-05T12:04:51Z"
updated_at: "2026-12-05T12:04:51Z"
inputs: ["notes-on-agent-drift-why-multi-agent-ai-systems-degrade-over-time-odella-blog", "focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation"]
provenance_urls: ["https://www.odella.ai/blog/agent-drift-multi-agent-llm-degradation-research", "https://arxiv.org/abs/2601.04170", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://arxiv.org/html/2505.24201v1"]
refutation_status: "untested"
answers_questions: ["Which dimensions of the Agent Stability Index carry the most signal for predicting inter-agent drift?"]
created: "2026-12-05T12:04:51Z"
date: "2026-12-05"
---
Agent synthesis

The ASI is a starting scaffold, not a universal score. According to the Odella summary of the Agent Drift paper, which of the twelve dimensions matter most, and how to weight them, will vary by system and use case, so a production deployment has to choose which of the response-consistency, tool-usage, reasoning-pathway, and inter-agent dimensions to instrument first rather than adopt a single composite threshold.

According to the sampled drift evergreen, focused multi-agent graphs drift even when each agent behaves per spec, so stability comes from an always-on observation layer that feeds back into routing, memory, and re-anchoring (see: focused multi-agent graphs still drift, so stability needs instrumentation). A composite index only pays off once its dimensions are weighted against the failure modes and the tasks of the system that runs it.

Which dimensions carry the most signal depends on what the system is asked to do. A router that fans out to specialists feels coordination drift before response-consistency drift. A system with heavy tool execution feels tool-usage instability before semantic drift. A dashboard built around a single weighting tunes the display, not the failure.

Start with the two or three dimensions that read out fastest in plain logs, track them over time, and revisit the weights as the failure shape of the deployment changes. The always-on instrumentation from the drift note stays in place. The ASI weights are what adapt per system.

## Where it comes from

- [[notes-on-agent-drift-why-multi-agent-ai-systems-degrade-over-time-odella-blog|Agent Drift: Why Multi-Agent AI Systems Degrade Over Time | Odella Blog]]

## What this builds on

- [[focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]]

## Entities mentioned

- [[Entities/Concept/always-on-observation-layer|always-on observation layer]] (Concept)
- [[Entities/Concept/asi|ASI]] (Concept)
- [[Entities/Concept/asi-weights|ASI weights]] (Concept)
- [[Entities/Concept/composite-index|composite index]] (Concept)
- [[Entities/Concept/coordination-drift|Coordination drift]] (Concept)
- [[Entities/Concept/focused-multi-agent-graphs|focused multi-agent graphs]] (Concept)
- [[Entities/Concept/response-consistency|response-consistency]] (Concept)
- [[Entities/Concept/semantic-drift|semantic drift]] (Concept)
- [[Entities/Concept/tool-usage|tool-usage]] (Concept)
- [[Entities/Concept/universal-score|universal score]] (Concept)
- [[Entities/Paper/agent-drift|Agent Drift]] (Paper)
