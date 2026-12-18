---
type: "evergreen"
title: "Recency-sliced scores expose the drift the aggregate hides"
created_at: "2026-12-18T13:08:36Z"
updated_at: "2026-12-18T13:08:36Z"
inputs: ["notes-on-your-eval-set-is-a-frozen-photograph-of-traffic-your-users-already-left-tianpan-co", "user-drift-not-system-drift-ages-the-eval-set"]
provenance_urls: ["https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph", "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["When does a sealed holdout eval suite go stale relative to production traffic?"]
---

# Recency-sliced scores expose the drift the aggregate hides

Agent synthesis

A frozen eval set ages as traffic moves, and the staleness hides inside the aggregate. According to [[notes-on-your-eval-set-is-a-frozen-photograph-of-traffic-your-users-already-left-tianpan-co|the frozen-photograph source]], production traffic drifts as users discover new use cases, abandon old patterns, and probe edges adversarially: the query that made up 30% of the suite can fall to 4% of live traffic. The suite still reports 87% to 91% while users walk out of frame, and two quarters later only about 55% of it reflects what users actually send.

The trap compounds. The queries users find painful sit past the decision boundary, far from the borderline-but-labelable cases the set is full of, so a model upgrade posts a healthy delta on the aggregate while the inputs that actually hurt users never improve. According to [[user-drift-not-system-drift-ages-the-eval-set|the user-drift note]], the distribution moves with the people: power users compress requests into fragments, skeptics probe guardrails, and everyone else relaxes after the novelty cliff, while the model itself stands still. The eval is brightest precisely where the action is thinnest (see: [[user-drift-not-system-drift-ages-the-eval-set|user drift, not system drift, ages the eval set]]).

The fix is slicing, not re-freezing. Keep a durable frozen regression core as an anchor, stratify fresh production samples by use case (roughly 1-5% per endpoint per week or biweekly), retire examples as aggressively as you add them, and report a score per cohort and per recency band: 94% on examples added a year ago against 73% on last month's examples quantifies the drift directly instead of burying it. Tag each example with the date it entered the set, and treat the suite as a hypothesis about current traffic that is already a little wrong every week. The next time a benchmark goes up, ask whose traffic it measures and whether those users are still here.

## Where it comes from

- [[notes-on-your-eval-set-is-a-frozen-photograph-of-traffic-your-users-already-left-tianpan-co|Your Eval Set Is a Frozen Photograph of Traffic Your Users Already Left - TianPan.co]]

## What this builds on

- [[user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]]
