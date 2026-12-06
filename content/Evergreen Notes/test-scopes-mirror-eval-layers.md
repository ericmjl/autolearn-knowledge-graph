---
type: "evergreen"
title: "Test scopes mirror eval layers"
created_at: "2026-11-23T09:06:58Z"
updated_at: "2026-11-23T09:06:58Z"
inputs: ["notes-on-test-wikipedia", "layered-evals-work-best-split-across-separate-calls"]
provenance_urls: ["https://en.wikipedia.org/wiki/Test", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should layered evals be automated in CI for agentic loops, and what do they miss when they run only at the end?"]
links: [{"to": "layered-evals-work-best-split-across-separate-calls", "rel": "extends", "why": "A builds on B’s layered-eval stack and adds the test-scope taxonomy, scope/cost mapping, and CI/agent-loop assignment."}]
created: "2026-11-23T09:06:58Z"
date: "2026-11-23"
---
Agent synthesis

Testing is not one activity but a family of scoped judgments, and agent eval stacks should inherit that structure. The taxonomy comes from the source note: test as assessment measures the respondent's knowledge, software testing covers computing and systems tests, engineering testing splits into metal, mechanical, proof, product, stress, and system testing, and statistical hypothesis testing is a separate branch. According to the layered-evals evergreen, the cadence is fast unit tests on every change, model and human eval on a set cadence, and A/B testing reserved for significant changes, each layer run as its own call.

The synthesis is that scope and cost rise together. A unit-scope check scopes the claim to a small function and costs almost nothing; a stress or system test scopes the claim to the whole structure and costs more; an A/B test scopes the claim to a cohort and costs the most. Mapping the two taxonomies shows that a CI pipeline which runs only a final eval after the agent ships collapses every scope into one check, exactly the single-test mistake the taxonomy warns against. The evaluation belongs at each level of the loop, not only at the end.

An agent loop benefits the same way: a unit-scope check inside the loop, a structural check at the task boundary, and a cohort check on significant changes. This keeps each layer honest about what it measures, because flatter checks hide the failures the higher-cost scopes catch (see: layered evals work best split across separate calls). Start by enumerating the product's test scopes, then assign each to an eval layer with its own cadence, and wire each layer into CI as a separate step.

## Where it comes from

- [[notes-on-test-wikipedia|Test - Wikipedia]]

## What this builds on

- [[layered-evals-work-best-split-across-separate-calls|Layered evals work best split across separate calls]]

## How it relates

- Extends [[layered-evals-work-best-split-across-separate-calls|Layered evals work best split across separate calls]]: A builds on B’s layered-eval stack and adds the test-scope taxonomy, scope/cost mapping, and CI/agent-loop assignment.

## Referenced by

- Extended by [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]: Note A builds on Note B's scope/layer structure and adds the product-specific, always-on cost/guardrail mechanism.

## Entities mentioned

- [[Entities/Concept/agent-loop|agent loop]] (Concept)
- [[Entities/Concept/eval-layer|eval layer]] (Concept)
- [[Entities/Concept/single-test-mistake|single-test mistake]] (Concept)
- [[Entities/Concept/test-scopes|Test scopes]] (Concept)
- [[Entities/Concept/unit-scope-check|unit-scope check]] (Concept)
- [[Entities/Method/b-testing|A/B testing]] (Method)
- [[Entities/Method/layered-evals|layered evals]] (Method)
- [[Entities/Tool/ci|CI]] (Tool)
