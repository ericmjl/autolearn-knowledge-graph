---
title: "drift"
---

Drift is the progressive degradation of agent behavior, decision quality, and inter-agent coherence over extended interaction sequences, and the shift of inputs, relationships, schemas, or scores over time.

**Type:** Concept  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]] — "Drift is not a glitch."
- [[Source Notes/notes-on-agent-drift-why-multi-agent-ai-systems-degrade-over-time-odella-blog|Notes on: Agent Drift: Why Multi-Agent AI Systems Degrade Over Time \| Odella Blog]] — "**Agent drift is progressive degradation, not a code change.**"
- [[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]] — "Drift comes in three forms: score drift, slice drift, and calibration drift."
- [[Source Notes/notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Notes on: Part 2: Evals as a deployment gate — and how to know when they drift]] — "all smell like drift"
- [[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]] — "Drift needs benchmarks, instrumentation, and constraint compilation."
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "It detects drift, refreshes representative samples"

## Relations

- depends on [[Entities/Concept/benchmarks|Benchmarks]] — "Drift needs benchmarks, instrumentation, and constraint compilation." ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- depends on [[Entities/Method/constraint-compilation|constraint compilation]] — "Drift needs benchmarks, instrumentation, and constraint compilation." ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- depends on [[Entities/Concept/instrumentation|instrumentation]] — "Drift needs benchmarks, instrumentation, and constraint compilation." ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- measured by [[Entities/Metric/agent-stability-index|Agent Stability Index]] — "The Agent Stability Index is a composite metric framework quantifying drift across twelve dimensions" ([[Source Notes/notes-on-agent-drift-why-multi-agent-ai-systems-degrade-over-time-odella-blog|Notes on: Agent Drift: Why Multi-Agent AI Systems Degrade Over Time \| Odella Blog]])
- has part [[Entities/Concept/calibration-drift|Calibration drift]] — "Drift comes in three forms: score drift, slice drift, and calibration drift." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])
- has part [[Entities/Concept/concept-drift|Concept drift]] — "Drift is not a glitch. Input distributions shift (data drift), the inputs-to-outputs relationship shifts (concept drift), and schemas shift (feature drift)" ([[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]])
- has part [[Entities/Concept/data-drift|Data drift]] — "Drift is not a glitch. Input distributions shift (data drift), the inputs-to-outputs relationship shifts (concept drift), and schemas shift (feature drift)" ([[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]])
- has part [[Entities/Concept/feature-drift|Feature drift]] — "Drift is not a glitch. Input distributions shift (data drift), the inputs-to-outputs relationship shifts (concept drift), and schemas shift (feature drift)" ([[Evergreen Notes/eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
