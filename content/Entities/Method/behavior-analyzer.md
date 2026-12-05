---
title: "Behavior Analyzer"
---

Behavior Analyzer is a runtime monitoring method that judges node and edge status in a multi-agent graph, running IBM Granite Guardian 3.2 and LlamaFirewall checks and rechecking suspicious paths at stricter thresholds.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]] — "the Behavior Analyzer judges node and edge status at runtime"
- [[Source Notes/notes-on-sentinelagent-graph-based-anomaly-detection-in-llm-based-multi-agent-systems|Notes on: SentinelAgent: Graph-based Anomaly Detection in LLM-based Multi-Agent Systems]] — "The Behavior Analyzer runs IBM Granite Guardian 3.2 and LlamaFirewall checks, then double-checks suspicious paths at stricter thresholds."

## Relations

- part of [[Entities/Paper/sentinelagent|SentinelAgent]] — "SentinelAgent's Event Monitor streams traces into the graph, the Behavior Analyzer judges node and edge status at runtime, and the Risk Responder emits tiered alerts with root-cause attribution and remediation recommendations" ([[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
