---
type: "evergreen"
title: "Release gates need Pass^k and cost per successful task, not one-run success"
created_at: "2026-12-01T10:01:48Z"
updated_at: "2026-12-01T10:01:48Z"
inputs: ["notes-on-your-agent-aced-the-task-will-it-do-it-again", "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest"]
provenance_urls: ["https://huggingface.co/blog/ibm-research/altk-evolve-consistency", "https://levystreet.com/engineering/ai-agent-evaluations/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["What does pass^k consistency and cost per successful task mean in practice for choosing a release gate?"]
links: [{"to": "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest", "rel": "extends", "why": "A builds on B’s real-case/sealed-holdout gate by adding the Pass^k consistency mechanism, the consistency-gap headline, and the diagnostic loop."}]
created: "2026-12-01T10:01:48Z"
date: "2026-12-01"
---
Agent synthesis

A release gate should require Pass^k consistency alongside Mean@k success rate and a cost-per-successful-task budget, because a single-run pass rate hides exactly the unreliability a user meets on the second identical request. The mechanism comes from two directions that only hold together. The sealed-holdouts note says a real-case suite reports cost per successful task and rejects two-point moves as noise at 50 tasks; the ALTK-Evolve source adds the quantitative reason one-run rates cannot hold a gate: a ReAct agent on AppWorld GPT-4.1 averages 77.4% (Mean@5) yet passes all five runs for only 53.0% of tasks, a consistency gap that reaches 30 points on hard tasks. Pass^k is the pessimistic mirror of pass@k, the fraction of tasks where all k runs succeed, and it widens with difficulty precisely where the release risk concentrates.

The two notes together make the gate operational: a gate that only sees one-run success looks strong on easy tasks and silent on hard ones, where the same prompt can flip on a near-tied decision. Greedy decoding and fixed seeds do not fix this, because they govern how a distribution becomes a token, not the distribution itself; only a flat decision point changed by platform nudges, compounded across dozens of steps, produces it. The diagnosis is cheap: one extra call per recorded decision step, sampling k=5 completions by default, no logits and no ground truth needed, and the flagged steps convert into consistency guidelines that halved the gap (24.4pp to 12.0pp same-task, with similar-scenario transfer of +13.0pp and mean accuracy preserved).

The synthesis is a two-axis gate: Mean@k and cost per successful task for affordability, Pass^k (k=3 minimum, k=5 for hard-tier tasks) for reliability, plus the consistency gap itself as the headline number. A gate that passes Mean@k but with a closing gap is not a release pass; it is a lucky rehearsal. Keep the suite versioned and run it on every prompt, tool or model change, and treat any new improvement as noise until two or more adjacent runs clear the bar. Do not reach for a bigger model first: consistency is orthogonal to capability, and the fix that survives both axes is the diagnostic loop of find-the-flip-prone-step, generate-the-guideline, re-run.

## Where it comes from

- [[notes-on-your-agent-aced-the-task-will-it-do-it-again|Your Agent Aced the Task. Will It Do It Again?]]

## What this builds on

- [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]

## How it relates

- Extends [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]: A builds on B’s real-case/sealed-holdout gate by adding the Pass^k consistency mechanism, the consistency-gap headline, and the diagnostic loop.
