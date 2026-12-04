---
type: "evergreen"
title: "Hold the held-out set untouched until the final evaluation, never during the loop"
created_at: "2026-12-03T00:02:30Z"
updated_at: "2026-12-03T00:02:30Z"
inputs: ["notes-on-meta-harness-end-to-end-optimization-of-model-harnesses", "stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest"]
provenance_urls: ["https://yoonholee.com/meta-harness/", "https://arxiv.org/html/2608.24804v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do proposer-hidden selection tasks and the holdout interact when harness evolution repeats across many iterations, and does the selection set need re-stratifying each round?"]
links: [{"to": "stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest", "rel": "extends", "why": "Note A builds on Note B's split by adding the Meta-Harness/ACE-style mechanism and the final-evaluation holdout framing."}]
created: "2026-12-03T00:02:30Z"
date: "2026-12-03"
---
Agent synthesis

Harness evolution stays honest when the held-out set is never consulted during the loop and the proposer only ever sees the search slice. The mechanism has two halves that reinforce each other. The new Meta-Harness note shows the proposer given a filesystem with the source, scores, and execution traces of every prior candidate (up to 10M tokens of diagnostic context per step, versus at most 26K for prior methods), so the proposer can trace a failure to the exact harness decision that caused it rather than guessing from a score. It runs ACE-style online evolution (labeled examples one at a time, memory updates, two candidates per iteration across 20 iterations) with all test sets held out until the final evaluation, and the same evolved harness transfers to five models unseen during search. The existing note adds the complementary split: the evolution pool is built from baseline failure mode, baseline score, and verifier pass rate, then split into proposer-visible search tasks and proposer-hidden selection tasks with matched distributions, with a holdout no proposal may read. Together they say the holdout is for the final call, not for every acceptance: the per-iteration loop uses the search slice and its own memory, and the held-out set stays untouched so the final number measures reusable design rather than adaptation to instances. The result is 40 candidates over 20 iterations, the selected harness matches prior program-search methods with 10x fewer evaluations, and gains persist on tasks excluded from evolution. Do not re-stratify the holdout or re-run selection against it each round. Run the baseline, match the search and selection slices on score, failure mode, and verifier pass rate, then leave the holdout alone until the final evaluation.

## Where it comes from

- [[notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Meta-Harness: End-to-End Optimization of Model Harnesses]]

## What this builds on

- [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]]

## How it relates

- Extends [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]]: Note A builds on Note B's split by adding the Meta-Harness/ACE-style mechanism and the final-evaluation holdout framing.

## Entities mentioned

- [[Entities/Concept/adaptation-to-instances|adaptation to instances]] (Concept)
- [[Entities/Concept/evolution-pool|evolution pool]] (Concept)
- [[Entities/Concept/held-out-set|held-out set]] (Concept)
- [[Entities/Concept/reusable-design|reusable design]] (Concept)
- [[Entities/Concept/search-slice|search slice]] (Concept)
- [[Entities/Concept/search-tasks|search tasks]] (Concept)
- [[Entities/Concept/selection-tasks|selection tasks]] (Concept)
- [[Entities/Method/ace-style-online-evolution|ACE-style online evolution]] (Method)
- [[Entities/Method/meta-harness|Meta-Harness]] (Method)
- [[Entities/Metric/verifier-pass-rate|verifier pass rate]] (Metric)
