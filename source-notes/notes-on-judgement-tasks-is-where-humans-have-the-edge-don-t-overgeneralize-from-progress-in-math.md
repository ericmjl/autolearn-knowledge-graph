---
type: "source-note"
title: "Notes on: Judgement Tasks Is Where Humans Have the Edge: Don’t Overgeneralize from Progress in Math and Code — The Hardest AI Problems Still Require More Work"
raw: "judgement-tasks-is-where-humans-have-the-edge-don-t-overgeneralize-from-progress-in-math"
url: "https://www.deeplearning.ai/the-batch/formal-verification-meets-unverifiable-judgement"
created_at: "2026-12-06T17:02:39Z"
updated_at: "2026-12-06T17:02:39Z"
---

# Notes on: Judgement Tasks Is Where Humans Have the Edge: Don’t Overgeneralize from Progress in Math and Code — The Hardest AI Problems Still Require More Work

- Source: [[judgement-tasks-is-where-humans-have-the-edge-don-t-overgeneralize-from-progress-in-math]]
- Link: <https://www.deeplearning.ai/the-batch/formal-verification-meets-unverifiable-judgement>

## What it says

Andrew Ng argues that the gulf between LLM performance on verifiable tasks and unverifiable judgement tasks is larger than most people realize. Verifiable tasks like coding and math have a right answer that can be checked automatically; judgement tasks, such as answering a customer complaint or choosing a product feature, have better and worse answers but no ground truth. RL gyms and reward functions, plus automated labels for verifiable tasks, drive faster progress on those tasks, while judgement tasks require laborious domain training, specific data collection, and hand-crafted reward functions. Learning theory also favors realizable tasks (where 0% error is achievable) over Bayes-error tasks, and verifiable benchmarks are easier to build and easier to score, so progress is reported more optimistically than reality justifies. Historical moments like Deep Blue, Watson, and AlphaGo led to over-optimistic expectations by overgeneralizing from single verifiable successes. Humans keep a context advantage on judgement tasks, and the recipe for improvement on them is still domain-specific, slow, and effortful.

## Claims drawn from this source

- **The gulf between verifiable and judgement tasks is larger than most people realize.** Verifiable tasks, like coding or solving math problems, have a right answer that can be checked automatically. Judgement tasks, such as how to respond to a customer complaint or how to form business strategies, do not have unambiguous, ground-truth correct answers, only better and worse ones.
- **RL and automated labels drive faster progress on verifiable tasks.** RL gyms let an LLM practice approaches and automatically check which are more successful via a reward function, and supervised learning on verifiable tasks can obtain unambiguous labels via automated labeling or human labelers. Defining the right label for a given output in judgement tasks is much harder.
- **Learning theory makes realizable tasks easier to learn.** Machine learning algorithms can learn faster for tasks where it is possible to get to 0% error (realizable tasks) than ones where the optimal error (Bayes error) is non-zero.
- **Verifiable tasks are easier to evaluate, creating optimistic impression.** It is more easily to evaluate performance on verifiable tasks since test sets are easier to create, which creates a more optimistic impression of progress than reality can justify. Judgement tasks have progress being made too, but data collection and eking out incremental progress is harder and slower.
- **Historical successes led to over-optimistic expectations.** AI beat the human world chess champion (Deep Blue), won Jeopardy (Watson), and excelled at Go (AlphaGo), each moment leading to hopes about AI's immediate applicability to other tasks that turned out to be over-optimistic.
- **The recipe for judgement tasks is labor-intensive and domain-specific.** The recipe is we can collect training data and train on a specific domain, laboriously craft reward functions that capture our goals, and so on. Supervised fine-tuning can help with unverifiable tasks, but it is slower and harder.
- **Humans keep a context advantage on judgement tasks.** As verifiable tasks get automated, the need for humans to do judgement tasks, which often requires drawing context from a bewilderingly large array of raw data and identifying the pieces that critically influence a decision, remains important. People continue to have a context advantage over LLMs for a long time.
