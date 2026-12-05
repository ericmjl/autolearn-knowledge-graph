---
title: "SentinelAgent"
---

SentinelAgent is a system-level anomaly detection framework for LLM-based multi-agent systems that models execution as a dynamic interaction graph and adds an LLM-powered oversight agent that observes, analyzes, and intervenes at runtime.

**Type:** Paper  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]] — "SentinelAgent adds the enforcement side: execution is modeled as a dynamic interaction graph"
- [[Source Notes/notes-on-sentinelagent-graph-based-anomaly-detection-in-llm-based-multi-agent-systems|Notes on: SentinelAgent: Graph-based Anomaly Detection in LLM-based Multi-Agent Systems]] — "It presents SentinelAgent, a system-level anomaly detection framework that models MAS execution as a dynamic interaction graph"

## Relations

- has part [[Entities/Method/behavior-analyzer|Behavior Analyzer]] — "SentinelAgent's Event Monitor streams traces into the graph, the Behavior Analyzer judges node and edge status at runtime, and the Risk Responder emits tiered alerts with root-cause attribution and remediation recommendations" ([[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]])
- has part [[Entities/Method/event-monitor|Event Monitor]] — "SentinelAgent's Event Monitor streams traces into the graph, the Behavior Analyzer judges node and edge status at runtime, and the Risk Responder emits tiered alerts with root-cause attribution and remediation recommendations" ([[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]])
- has part [[Entities/Method/risk-responder|Risk Responder]] — "SentinelAgent's Event Monitor streams traces into the graph, the Behavior Analyzer judges node and edge status at runtime, and the Risk Responder emits tiered alerts with root-cause attribution and remediation recommendations" ([[Evergreen Notes/focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
