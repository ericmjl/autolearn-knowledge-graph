---
type: "raw-source"
title: "Judgement Tasks Is Where Humans Have the Edge: Don’t Overgeneralize from Progress in Math and Code — The Hardest AI Problems Still Require More Work"
url: "https://www.deeplearning.ai/the-batch/formal-verification-meets-unverifiable-judgement"
url_aliases: []
url_sha256: "d2dc60d9933b9030"
fetched_at: "2026-12-06T17:01:44Z"
fetch_status: "ok"
added: "2026-12-06T17:01:44Z"
---

# Judgement Tasks Is Where Humans Have the Edge: Don’t Overgeneralize from Progress in Math and Code — The Hardest AI Problems Still Require More Work

- What this is: Web page from DeepLearning.AI, by Analytics DeepLearning AI, dated 2026-10-16.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How do harness-evolution systems stay honest when the evolution tasks are unverifiable or stochastic, rather than deterministic benchmarks with verifiers?
- Link: <https://www.deeplearning.ai/the-batch/formal-verification-meets-unverifiable-judgement>

---

Judgement Tasks Is Where Humans Have the Edge Don’t Overgeneralize from Progress in Math and Code — The Hardest AI Problems Still Require More Work
Dear friends,
The gulf between LLM performance on verifiable tasks vs. unverifiable tasks that require judgement is larger than most people realize. Verifiable tasks, like coding or solving math problems, have a right answer that can be checked automatically. Judgement tasks — like how to respond to a customer complaint, how to organize data collection for your AI project, what product feature to add, or how to form business strategies — don’t have unambiguous, ground-truth, correct answers. But they do have better and worse answers.
We have much better techniques for training AI systems to do well on verifiable tasks. As a result, progress on performing such tasks has been much faster than for judgement tasks. In the case of LLMs, RL (reinforcement learning) has been a huge driver of progress. We can set up RL gyms, or simulation environments, in which we let an LLM practice different ways to approach a task; then we automatically check which approaches are more successful (as measured by a reward function) and tune the model’s parameters to take the successful approaches more often.
For supervised learning tasks, too, verifiable tasks are easier to improve performance on. We can obtain unambiguous labels for verifiable tasks, either via automated labeling or by asking human labelers. Defining the right label for a given output in judgment tasks is much harder.
Furthermore, learning theory shows that machine learning algorithms can learn faster for tasks where it is possible to get to 0% error (called realizable tasks in the literature) than ones where the optimal error (called Bayes error) is non-zero.
It’s true that applying supervised fine-tuning to LLMs can help them learn to perform unverifiable tasks, and progress is being made here too, but data collection and eking out incremental progress is harder and slower. Intelligence is jagged, and we do have a recipe for improving AI’s capability for judgement tasks: We can collect training data and train on a specific domain, laboriously craft reward functions that capture our goals, and so on. For the subset of applications where this is valuable, businesses will invest to get this work done faster.
Society also has a long history of looking at AI’s performance on a subset of tasks and overgeneralizing its capabilities. We saw this when AI beat the human world chess champion (Deep Blue), won Jeopardy (Watson), and excelled at Go (AlphaGo). Each of these moments led to hopes about AI’s immediate applicability to other tasks that turned out to be over-optimistic. Further, we can more easily evaluate performance on verifiable tasks (since test sets are easier to create) than unverifiable ones, which creates a more optimistic impression of progress than reality can justify.
To be clear, there is a lot to be optimistic about in AI — including progress on verifiable tasks and judgement tasks! But the tremendous progress on verifiable tasks, coupled with hype around AGI and RSI, is leading people to overgeneralize to AI’s ability to do judgement tasks well. In the long term, I remain bullish about AI’s ability to do this well too, but a lot of work remains ahead.
One interesting challenge for AI Engineers is that, as verifiable tasks get automated, the need for humans to do judgement tasks — which often requires drawing context from a bewilderingly large array of raw data and identifying the pieces that critically influence a decision — remains important. As I’ve written before, I expect people to continue to have a context advantage over LLMs on many tasks for a long time.
Keep building!
Andrew
