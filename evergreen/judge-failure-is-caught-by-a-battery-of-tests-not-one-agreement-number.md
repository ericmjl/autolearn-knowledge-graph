---
type: "evergreen"
title: "Judge failure is caught by a battery of tests, not one agreement number"
created_at: "2026-12-25T06:13:25Z"
updated_at: "2026-12-25T06:13:25Z"
inputs: ["notes-on-lesson-2-4-common-judge-failure-modes-buildevals", "judge-drift-is-found-by-re-running-the-unchanged-calibration-set-not-by-the-headline"]
provenance_urls: ["https://buildevals.com/lessons/2-4-common-judge-failure-modes", "https://scorable.ai/post/multi-turn-llm-evaluation-techniques-2026", "https://latenteval.ai/research/llm-as-a-judge-bias", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression", "https://aitechconnect.in/tips/production-drift-detection-llm-evals", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4"]
refutation_status: "untested"
answers_questions: ["What is the minimum size and refresh cadence for a frozen calibration set before re-score drift signal is trustworthy, and what does it show when model regression and judge drift both move?"]
---

# Judge failure is caught by a battery of tests, not one agreement number

Agent synthesis

Judge bias is inherited, not random, and one agreement number cannot see the shape of the damage. The frozen re-run can prove that the judge moved, but not which bias moved or why; the battery is what turns a dip into a diagnosis. According to [[notes-on-lesson-2-4-common-judge-failure-modes-buildevals|the Buildevals source]], position bias is the flip rate on order-swapped pairwise runs (95% same-order agreement is usable, 70% is a coin with extra steps), verbosity is the pass-rate gap per length bucket against human labels (under 50 words, 50 to 150, over 150), leniency is the fail-side row of the confusion matrix, self-enhancement is the split of family disagreement on the same fifty outputs, no-reference is re-deriving twenty verdicts by hand, and clustering is the histogram of raw scores concentrated on 6, 7, or 8. Every test reuses the calibration set, the pairwise runs, and the stored verdicts, so the full battery is an afternoon, run at standup and after every mitigation change.

The drift re-run is the control experiment underneath the battery. According to [[notes-on-lesson-2-4-common-judge-failure-modes-buildevals|the Buildevals source]] again, the frozen control holds fifty outputs with human labels and baseline numbers (raw agreement, fail-side rate), stored beside the judge prompt version and judge model version that produced them; the re-run happens monthly and after any provider upgrade, deprecation notice, or prompt edit, at temperature 0 on the same fifty inputs; and the diff against baseline alarms on a threshold pre-committed before the signal moves, say five or more points. Inputs and labels did not change, so every flipped verdict isolates the judge. A dashboard dip otherwise burns three days of bisecting agent changes; the frozen re-run settles it before lunch.

This pairs with [[judge-drift-is-found-by-re-running-the-unchanged-calibration-set-not-by-the-headline|the frozen-set re-run note]], which holds inputs, labels, and task distribution still so only the judge moves; the battery adds the axis of what moved. Track pass rates per criterion, per judge, so a drifting faithfulness judge does not get diluted into an average behind five stable ones. Store the judge model and prompt version with every verdict, and sample ten verdicts a week and read them against the transcripts. Alarm threshold, battery results, and the re-score belong in one report, and the headline number stays out of the decision.

## Where it comes from

- [[notes-on-lesson-2-4-common-judge-failure-modes-buildevals|Lesson 2.4: Common judge failure modes | buildevals]]

## What this builds on

- [[judge-drift-is-found-by-re-running-the-unchanged-calibration-set-not-by-the-headline|Judge drift is found by re-running the unchanged calibration set, not by the headline regression]]
