---
type: "evergreen"
title: "Sealed holdouts and real-case task suites keep agent evals honest"
created_at: "2026-11-25T16:02:02Z"
updated_at: "2026-11-25T16:02:02Z"
inputs: ["notes-on-ai-agent-evaluations-task-suites-and-pass-criteria", "product-specific-evals-beat-generic-benchmarks"]
provenance_urls: ["https://levystreet.com/engineering/ai-agent-evaluations/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do product teams structure holdout sets and task-specific eval suites to avoid agent overfitting, and what cadence keeps them honest?"]
links: [{"to": "product-specific-evals-beat-generic-benchmarks", "rel": "extends", "why": "Note A builds on Note B's task-aligned/held-out evaluation claim by adding a concrete cadence, real-case sampling, deterministic seeds, grading of final state/trace, and pass^k/cost reporting."}]
created: "2026-11-25T16:02:02Z"
date: "2026-11-25"
---
Agent synthesis

Product teams avoid agent overfitting by splitting a versioned task suite into a development set they tune against and a sealed holdout run only before releases and model upgrades. The mechanism works because the suite measures the real task rather than the 50 cases the team tuned against: it samples 50 to 150 real cases stratified by type, fixes seed states so the environment is deterministic, and grades final system state and the step trace rather than the agent's own claim of success.

The cadence is the load-bearing part. A smoke suite runs on every prompt, tool or model change; the full suite with repeats gates every release; the holdout runs before model or provider upgrades; and a graded sample of real production runs feeds new failures back into the suite weekly. Version everything together so a score always means the same thing, and report pass^k consistency and cost per successful task, not one-run success. A two-point move between releases is noise at 50 tasks, so the gate should require sustained improvement, not single-run wins (see: product-specific evals beat generic benchmarks).

Cost stays flat: 60 tasks at 5 trials each runs about US$120 per full suite at US$0.40 per run, which is cheap enough to run often. Keep the suite in your own repository and runner, and treat hosted evaluation services as decoration rather than the instrument.

## Where it comes from

- [[notes-on-ai-agent-evaluations-task-suites-and-pass-criteria|AI Agent Evaluations: Task Suites and Pass Criteria]]

## What this builds on

- [[product-specific-evals-beat-generic-benchmarks|Product-Specific Evals Beat Generic Benchmarks]]

## How it relates

- Extends [[product-specific-evals-beat-generic-benchmarks|Product-Specific Evals Beat Generic Benchmarks]]: Note A builds on Note B's task-aligned/held-out evaluation claim by adding a concrete cadence, real-case sampling, deterministic seeds, grading of final state/trace, and pass^k/cost reporting.

## Referenced by

- Extended by [[release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]]: A builds on B’s real-case/sealed-holdout gate by adding the Pass^k consistency mechanism, the consistency-gap headline, and the diagnostic loop.
- Extended by [[sealing-traffic-derived-holdouts-stops-eval-set-overfitting|Sealing traffic-derived holdouts stops eval-set overfitting]]: A builds on B's sealed-holdout/real-case-suite idea and adds new conditions and mechanisms: a 15% per-category floor, quarterly holdout rotation, online production signals, and Active/Holdout gap quantification.

## Entities mentioned

- [[Entities/Concept/agent-overfitting|agent overfitting]] (Concept)
- [[Entities/Concept/development-set|development set]] (Concept)
- [[Entities/Concept/generic-benchmarks|generic benchmarks]] (Concept)
- [[Entities/Concept/product-specific-evals|product-specific evals]] (Concept)
- [[Entities/Concept/sealed-holdout|sealed holdout]] (Concept)
- [[Entities/Concept/task-suite|task suite]] (Concept)
- [[Entities/Metric/cost-per-successful-task|cost per successful task]] (Metric)
- [[Entities/Metric/pass-k-consistency|pass^k consistency]] (Metric)
