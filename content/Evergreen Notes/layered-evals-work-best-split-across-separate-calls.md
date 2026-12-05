---
type: "evergreen"
title: "Layered evals work best split across separate calls"
created_at: "2026-11-21T03:02:25Z"
updated_at: "2026-11-30T07:04:21Z"
inputs: ["notes-on-your-ai-product-needs-evals-hamel-husain", "notes-on-building-effective-agents-anthropic", "notes-on-how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana"]
provenance_urls: ["https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents", "https://asana.com/inside-asana/custom-llm-evaluation-ai-teammates"]
refutation_status: "untested"
answers_questions: ["What does splitting guardrails and evals across separate LLM calls cost in latency and token spend, and when is it not worth it?"]
created: "2026-11-21T03:02:25Z"
date: "2026-11-21"
---
Agent synthesis

Evals work best as a layered stack of unit tests, model/human eval, and A/B testing, split across separate LLM calls rather than embedded in one prompt, and split again at the call-type level when a single execution fans out. The mechanism is that each layer and each call type carries a distinct cost and cadence: fast, scoped unit tests run on every change, model and human eval runs on a set cadence, and A/B testing is reserved for significant changes, while an agent execution may hide up to seven different kinds of LLM calls behind one user-facing reply. One aggregate pass rate averages away exactly the differences that decide which model wins per call.

Hamel Husain's "Your AI Product Needs Evals" supplies the layered stack, with product-specific evals over generic benchmarks. Anthropic's "Building effective agents" supplies the call-separation principle: guardrails and evals work better when they are their own call, with parallelization across independent subtasks. According to the Asana source, the fan-out mechanism is that a single AI Teammates execution can involve up to seven distinct types of LLM calls, each with its own prompt, job, and latency-cost-quality weights, so models are evaluated separately per execution type, with a four-stage pipeline (code-run evals, end-to-end benchmarks, roll-up analysis, internal dogfooding) that turns results into per-call-type model recommendations. Asana also holds its models to "fix the mistake with prompts and context before holding it accountable," since optimizations that worked for older models may not suit newer ones and provider defaults differ.

Together, the three inputs show that separation is a rule at two scales: the layered eval stack separated from the generation call, and the per-call-type split when execution fans out. The practical floor is the code-run eval, which absorbs the simpler, deterministic interactions and produces cost, latency, and correctness summaries fast enough for every change. The split is not worth it for those simple calls; it is worth it for the fan-out, where the aggregate hides the expensive or slow path.

Build the layered stack, run each layer as its own check, give the fan-out its own per-call-type eval surface, and let the cheap code-run stage absorb the simple calls.

## Where it comes from

- [[notes-on-your-ai-product-needs-evals-hamel-husain|Your AI Product Needs Evals (Hamel Husain)]]
- [[notes-on-building-effective-agents-anthropic|Building effective agents (Anthropic)]]
- [[notes-on-how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates-asana|How Asana built a custom LLM evaluation framework for AI Teammates • Asana]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[capability-evals-climb-regression-suites-hold-the-line|Capability evals climb; regression suites hold the line]]: Note A builds on Note B's layered/separate-call placement and adds the capability-to-regression lifecycle and promotion rule.
- Extended by [[held-out-evaluation-gates-harness-evolution-layered-checks-only-guide-it|Held-out evaluation gates harness evolution, layered checks only guide it]]: Note A builds on Note B’s layered/separate-call eval discipline and adds the held-out gating mechanism for harness optimization.
- Extended by [[test-scopes-mirror-eval-layers|Test scopes mirror eval layers]]: A builds on B’s layered-eval stack and adds the test-scope taxonomy, scope/cost mapping, and CI/agent-loop assignment.

## Entities mentioned

- [[Entities/Concept/layered-stack|layered stack]] (Concept)
- [[Entities/Method/b-testing|A/B testing]] (Method)
- [[Entities/Method/code-run-evals|code-run evals]] (Method)
- [[Entities/Method/four-stage-pipeline|four-stage pipeline]] (Method)
- [[Entities/Method/unit-tests|unit tests]] (Method)
- [[Entities/Tool/ai-teammates|AI Teammates]] (Tool)
- [[Entities/Paper/building-effective-agents|Building effective agents]] (Paper)
- [[Entities/Paper/how-asana-built-a-custom-llm-evaluation-framework-for-ai-teammates|How Asana built a custom LLM evaluation framework for AI Teammates]] (Paper)
- [[Entities/Paper/your-ai-product-needs-evals|Your AI Product Needs Evals]] (Paper)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
- [[Entities/Organization/asana|Asana]] (Organization)
- [[Entities/Person/hamel-husain|Hamel Husain]] (Person)
