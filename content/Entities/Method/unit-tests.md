---
title: "unit tests"
---

Unit tests are fast, scoped checks that run on every change and prove a system's parts work, but they do not prove that a multi-agent swarm works as a whole.

**Type:** Method  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/layered-evals-work-best-split-across-separate-calls|Layered evals work best split across separate calls]] — "Evals work best as a layered stack of unit tests, model/human eval, and A/B testing"
- [[Source Notes/notes-on-multi-agent-simulation-how-to-test-complex-agentic-workflows-in-a-sandbox-before-they|Notes on: Multi-Agent Simulation: How to Test Complex Agentic Workflows in a Sandbox Before They Touch Production]] — "Unit tests are necessary but insufficient for multi-agent swarms."
- [[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]] — "something unit tests never measured"
- [[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]] — "Unit tests prove a swarm's parts work"

## Relations

- contrasts with [[Entities/Concept/simulation|simulation]] — "Unit tests prove a swarm's parts work; simulation is the only honest check of what emerges from the wiring." ([[Evergreen Notes/simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]])
- part of [[Entities/Concept/layered-stack|layered stack]] — "Evals work best as a layered stack of unit tests, model/human eval, and A/B testing" ([[Evergreen Notes/layered-evals-work-best-split-across-separate-calls|Layered evals work best split across separate calls]])
- contrasts with [[Entities/Concept/deterministic-parser-eval|deterministic parser eval]] — "The deterministic parser eval caught a six-file regression hidden behind six improved codebases, something unit tests never measured." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- contrasts with [[Entities/Method/evals|evals]] — "Evals catch trade-offs hidden behind green unit tests." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
