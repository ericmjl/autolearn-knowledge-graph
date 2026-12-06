---
title: "guardrails"
---

Guardrails are runtime checks that block or steer risky actions during execution, enforcing safety and quality in real time rather than flagging problems after the fact.

**Type:** Concept  
**Mentioned in:** 7 notes

## Notes that mention it

- [[Source Notes/notes-on-agent-observability-splunk-ca1da2|Notes on: Agent Observability \| Splunk]] — "Splunk Agent Observability instead brings together evaluation, observability, tokenomics, and guardrails so teams can prove agents are right and know what they cost."
- [[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]] — "evaluations are converted into runtime guardrails that block or steer risky actions"
- [[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]] — "checks that must happen during execution, such as guardrails, go to client-side evaluators"
- [[Source Notes/notes-on-the-lethal-trifecta-for-ai-agents-simon-willison|Notes on: The lethal trifecta for AI agents (Simon Willison)]] — "guardrails are unreliable"
- [[Evergreen Notes/prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication|Prompt injection defeats prompt defenses; separate data, content, and communication]] — "guardrails are not trustworthy"
- [[Evergreen Notes/redundant-multi-agent-systems-need-sandboxed-testing-and-guardrails|Redundant Multi-Agent Systems Need Sandboxed Testing and Guardrails]] — "demand sandboxed testing and guardrails"
- [[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]] — "demand sandboxed testing and guardrails before deployment"

## Relations

- depends on [[Entities/Method/sandboxed-simulation|sandboxed simulation]] — "sandboxed simulation is the concrete harness for those guardrails" ([[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]])
- measured by [[Entities/Metric/detection-rate|detection rate]] — "Vendor guardrails claim high detection rates (e.g., 95%), but no 100% reliable prevention is known; 95% is a failing grade in web security." ([[Source Notes/notes-on-the-lethal-trifecta-for-ai-agents-simon-willison|Notes on: The lethal trifecta for AI agents (Simon Willison)]])
- part of [[Entities/Concept/agent-observability|Agent observability]] — "Splunk Agent Observability instead brings together evaluation, observability, tokenomics, and guardrails so teams can prove agents are right and know what they cost." ([[Source Notes/notes-on-agent-observability-splunk-ca1da2|Notes on: Agent Observability \| Splunk]])
- contrasts with [[Entities/Method/online-evaluators|online evaluators]] — "Online evaluators cannot block unsafe responses in flight. Online evaluators run asynchronously after ingestion, so they add no latency but scores appear after a short delay; checks that must happen during execution, such as guardrails, go to client-side evaluators" ([[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]])
- depended on by [[Entities/Concept/emergent-drift|Emergent drift]] — "emergent drift, protocol drift, and observability gaps demand sandboxed testing and guardrails before deployment" ([[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]])
- depended on by [[Entities/Concept/observability-gaps|observability gaps]] — "emergent drift, protocol drift, and observability gaps demand sandboxed testing and guardrails before deployment" ([[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]])
- depended on by [[Entities/Concept/protocol-drift|protocol drift]] — "emergent drift, protocol drift, and observability gaps demand sandboxed testing and guardrails before deployment" ([[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
