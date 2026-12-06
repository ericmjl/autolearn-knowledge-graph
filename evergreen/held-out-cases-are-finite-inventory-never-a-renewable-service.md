---
type: "evergreen"
title: "Held-out cases are finite inventory, never a renewable service"
created_at: "2026-12-02T01:02:51Z"
updated_at: "2026-12-02T01:02:51Z"
inputs: ["notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai", "product-specific-evals-beat-generic-benchmarks"]
provenance_urls: ["https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do you design holdout sets for product-specific evals without overfitting while keeping cost-accuracy optimization practical?"]
links: [{"to": "product-specific-evals-beat-generic-benchmarks", "rel": "extends", "why": "Note A builds on Note B's held-out/cost-accuracy claim and adds a new inventory/accounting mechanism and route-control/read-only rules."}]
---

# Held-out cases are finite inventory, never a renewable service

Agent synthesis

Held-out cases are finite inventory, not a renewable service: every exposure spends one, so an eval harness needs an accounting discipline, not just a split. According to [[product-specific-evals-beat-generic-benchmarks|the product-specific-evals note]], held-out evaluation plus cost-accuracy optimization produce agents that work beyond the benchmark; according to [[notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|the new SygentAI source]], the inventory problem is concrete and route-control and read-only rules are added. Four channels burn cases: vendor training, direct exposure during development, fitting through the human loop, and persistence inside agent workspaces. Near-duplicates inherit the burn until proven otherwise.

The mechanism is metering, not cleverness. Split dev and holdout hard: the dev set gets unlimited looks, the holdout gets aggregate numbers and case IDs only, one run per release candidate, never twice on the same config, every run recorded with date, model, and config. Refill from production: sample live cases, freeze them with ground truth, quarantine them, and let them become eligible only after a window. Route the holdout deliberately if the provider trains on interactions, and keep the run read-only so the agent cannot write its own answer down. Sealing and rotation close the loop in another note (see: [[sealing-traffic-derived-holdouts-stops-eval-set-overfitting|sealing traffic-derived holdouts stops eval-set overfitting]]).

Neither input alone says the holdout is a ledger. [[product-specific-evals-beat-generic-benchmarks|The eval note]] says holdouts make agents generalize past the benchmark; [[notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|the new source]] says the holdout is a finite supply with a budget of looks that can be spent by four different channels. Together they give the holdout discipline: count, split, budget, refill, route, keep read-only.

Start with an exposure ledger before the harness: count genuinely hard cases, split dev and holdout hard, budget the looks, refill from production, and never let a holdout case reach a model.

## Where it comes from

- [[notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|Your held-out cases get spent the moment the agent sees them, Blog, SygentAI]]

## What this builds on

- [[product-specific-evals-beat-generic-benchmarks|Product-Specific Evals Beat Generic Benchmarks]]

## How it relates

- Extends [[product-specific-evals-beat-generic-benchmarks|Product-Specific Evals Beat Generic Benchmarks]]: Note A builds on Note B's held-out/cost-accuracy claim and adds a new inventory/accounting mechanism and route-control/read-only rules.
