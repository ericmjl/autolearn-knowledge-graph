---
type: "evergreen"
title: "Harness evolution stays honest only while the tasks stay verifiable"
created_at: "2026-12-06T17:08:59Z"
updated_at: "2026-12-06T17:08:59Z"
inputs: ["notes-on-judgement-tasks-is-where-humans-have-the-edge-don-t-overgeneralize-from-progress-in-math", "stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest"]
provenance_urls: ["https://www.deeplearning.ai/the-batch/formal-verification-meets-unverifiable-judgement", "https://arxiv.org/html/2608.24804v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do harness-evolution systems stay honest when the evolution tasks are unverifiable or stochastic, rather than deterministic benchmarks with verifiers?"]
---

# Harness evolution stays honest only while the tasks stay verifiable

Agent synthesis

Harness evolution stays honest only while the tasks stay verifiable. The honesty mechanism is a two-gate split: proposer-visible search tasks, proposer-hidden selection tasks with matched distributions, and a holdout that no proposal or acceptance may read. That discipline assumes a task with a right answer, the one place where acceptance can be a verified improvement while the proposer cannot see what it is held out against.

According to [[notes-on-judgement-tasks-is-where-humans-have-the-edge-don-t-overgeneralize-from-progress-in-math|the judgement-tasks source]], the gulf between LLM performance on verifiable tasks and on judgement tasks is larger than most people realize. Verifiable problems, like coding or solving math, have a right answer that anyone can check automatically. Judgement tasks, such as picking a product feature or handling a customer complaint, have better and worse answers with no ground truth. RL gyms and automated labels drive real progress on the verifiable side; defining the right label for a judgement output is much harder, and crafting reward functions for those tasks is laborious. Test sets are also much easier to build for verifiable tasks, so judgement-task progress gets reported more optimistically than reality justifies.

The history of AI headlines repeats the same pattern. Deep Blue's title win, Watson's Jeopardy run, and AlphaGo's Go performance all sat on verifiable ground, and each fed hopes about applicability to unverifiable work that did not hold. Learning theory explains the repeat: algorithms learn faster on realizable tasks, where 0% error is achievable, than on Bayes-error tasks, and judgement tasks live on the Bayes-error side. A stratified split over judgement tasks would still look honest on the surface, matching baseline score and pass rate across the slices, but the holdout number would read as a generalization gain over instances nobody can grade.

According to [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|the stratified-search note]], the holdout must live outside the loop; according to [[notes-on-judgement-tasks-is-where-humans-have-the-edge-don-t-overgeneralize-from-progress-in-math|the judgement-tasks source]], the tasks themselves can block certification. Run evolution on verifiable slices and keep the hidden selection gate; on judgement-heavy tasks, treat the split as a screening discipline, not proof, and let a human or a live rubric be the acceptance gate. Do not quote a stratified holdout number over unverifiable tasks as a generalization gain.

## Where it comes from

- [[notes-on-judgement-tasks-is-where-humans-have-the-edge-don-t-overgeneralize-from-progress-in-math|Judgement Tasks Is Where Humans Have the Edge: Don’t Overgeneralize from Progress in Math and Code — The Hardest AI Problems Still Require More Work]]

## What this builds on

- [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]]
