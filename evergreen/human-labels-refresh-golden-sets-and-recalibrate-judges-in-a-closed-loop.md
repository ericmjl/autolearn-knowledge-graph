---
type: "evergreen"
title: "Human labels refresh golden sets and recalibrate judges in a closed loop"
created_at: "2026-12-14T03:20:23Z"
updated_at: "2026-12-14T03:22:47Z"
inputs: ["notes-on-how-to-run-human-in-the-loop-evaluation-for-large-language-model-llm-apps-fiddler-ai-blog", "a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic"]
provenance_urls: ["https://www.fiddler.ai/blog/human-in-the-loop-evaluation-llm-apps", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does a periodic golden-set refresh cycle suffice when production traffic drifts continuously, or does the golden set need continuous online re-labeling?"]
---

# Human labels refresh golden sets and recalibrate judges in a closed loop

Agent synthesis

Human labels refresh golden sets and recalibrate judges in a closed loop, not a one-time gate. Production traffic feeds stratified human review, the labels re-annotate the golden set and calibrate the automated judges, and the failures that surface feed the next review round. In [[notes-on-how-to-run-human-in-the-loop-evaluation-for-large-language-model-llm-apps-fiddler-ai-blog|the new source]], review happens against the full trace, prompt, context, tools, intermediate spans and final output, because answer-only review collapses multi-step work into a single bad-answer label and hides bad retrieval, planning loops, and tool errors.

The batch step from [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|the sampled note]] is: freeze a production sampling window, re-label under the current rubric, re-run a calibration subset, publish a new immutable dataset. The cadence around that batch step comes from [[notes-on-how-to-run-human-in-the-loop-evaluation-for-large-language-model-llm-apps-fiddler-ai-blog|the new source]]: a small random baseline (about 2%) keeps calibration honest, and the rest of the queue routes by intent, with multi-judge disagreement, thumbs-down feedback, policy-sensitive intents, and long or costly traces as the named routes. Agreement is tracked with a chance-corrected metric like Cohen's kappa rather than raw percent, each annotation carries a rubric_id, and randomized, blinded calibration rounds keep auto-scores out of the reviewer UI.

The synthesis is the closure of the loop. Production runs automated scoring on high-volume traffic, tens of thousands of traces per day, while humans handle stratified review, and production annotations flow back into the next offline experiment. A live metric drop, groundedness below minus 0.05 over seven days, enqueues a fresh sample. In [[notes-on-how-to-run-human-in-the-loop-evaluation-for-large-language-model-llm-apps-fiddler-ai-blog|the new source]], automated scores reach only moderate agreement with experts (68% in dietetics, 64% in mental health in one pairwise study) and share model blind spots such as verbosity and position bias, so blinded calibration and re-validation after every material change keep the gate honest where a stale frozen baseline is positively misleading. Run blinded rounds, re-run the fixed golden set on every material change, and treat human review and live monitoring as one coupled system.

## Where it comes from

- [[notes-on-how-to-run-human-in-the-loop-evaluation-for-large-language-model-llm-apps-fiddler-ai-blog|How to Run Human-in-the-Loop Evaluation for Large Language Model (LLM) Apps | Fiddler AI Blog]]

## What this builds on

- [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]]
