---
title: "regression suite"
---

A regression suite is a continuously maintained set of eval cases built from confirmed failures and incidents that checks whether an agent still handles tasks it used to, catching drift and gating releases.

**Type:** Concept  
**Also called:** regression suites  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]] — "you redact the trace and add it to the regression suite; the suite grows by confirmed evidence, not by speculation"
- [[Evergreen Notes/golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]] — "a product-specific eval set is a continuously maintained regression suite for behavior"
- [[Source Notes/notes-on-demystifying-evals-for-ai-agents|Notes on: Demystifying evals for AI agents]] — "high-pass capability evals graduate into regression suites"
- [[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]] — "turns confirmed failures into a regression suite"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "a regression suite built from incidents"
- [[Source Notes/notes-on-your-eval-suite-has-a-variance-problem-before-it-has-a-score-problem|Notes on: Your eval suite has a variance problem before it has a score problem]] — "a capability suite that no longer separates candidate from baseline must graduate its tasks into the regression suite"

## Relations

- part of [[Entities/Concept/agent-evals|agent evals]] — "Arize's tutorial builds agent evals from traces as a closed loop. It starts with manual trace review and open/axial coding to derive a failure taxonomy, covers the capability-versus-regression split, calibrates LLM judges against human-labeled reference sets with precision, recall, and coverage, and turns confirmed failures into a regression suite." ([[Source Notes/notes-on-how-to-build-agent-evals-from-traces|Notes on: How to build agent evals from traces]])
- part of [[Entities/Concept/minimal-production-set|minimal production set]] — "the minimal production set for evals on LLM agents: a capability suite for target scenarios, a regression suite built from incidents" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])
- has part [[Entities/Concept/capability-evals|capability evals]] — "high-pass capability evals graduate into regression suites" ([[Source Notes/notes-on-demystifying-evals-for-ai-agents|Notes on: Demystifying evals for AI agents]])
- has part [[Entities/Concept/production-failure|production failure]] — "After a confirmed production failure, you redact the trace and add it to the regression suite" ([[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
