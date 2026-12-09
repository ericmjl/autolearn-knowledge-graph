---
type: "evergreen"
title: "A frozen human-anchor e-process separates judge drift from system drift"
created_at: "2026-12-09T20:11:43Z"
updated_at: "2026-12-09T20:11:43Z"
inputs: ["notes-on-who-drifted-the-system-or-the-judge-anytime-valid-attribution-in-llm-evaluation-pipelines", "a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument", "anchor-set-calibration-and-trace-visibility-together-catch-judge-drift"]
provenance_urls: ["https://arxiv.org/html/2606.15474", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://qaskills.sh/blog/llm-eval-judge-model-drift-detection", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3"]
refutation_status: "untested"
answers_questions: ["How does a team distinguish a real candidate improvement in an eval score from a silent judge-version drift, and what are the operational steps when a judge refresh moves the dashboard?"]
---

# A frozen human-anchor e-process separates judge drift from system drift

Agent synthesis

A frozen human-labeled anchor set, re-scored at a steady interleave and wrapped in a guard-window e-process, separates a silent judge change from a real system regression. The anchors are held out before monitoring begins, so the product's drift can never reach them; only a judge change moves the gap between the anchor scores and the frozen human labels. A cheap judge scores every item while the strong judge samples under a budget, and the main e-process accrues evidence of system drift per rubric and stratum while the anchor e-process watches the frozen gap. A guard-window rule combines the two stopping times into an explicit verdict of none, system, or judge: when both fire within the window, the verdict is judge, because a contaminated reference invalidates the main alarm. The design law is that the anchor process must out-run the main process it guards. Under-provisioned anchors (k=50, interleave rate 1/20) let genuine judge drift land in the system verdict in 48-50 of 60 runs on HelpSteer2, while the featured configuration (k=200 anchors, rate 1/5, guard width 300) catches a silent gemini-3.1-pro to 3.5-flash bump in 60/60 runs with zero judge-to-system misattribution. The monitor runs at about 0.64 of the cost of strong-judging every item.

This layer sits under [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|the gate that treats a provider refresh as a new instrument]]: that gate pins judge snapshots and gates the merge on the pinned state, but the per-item comparison it runs still reads numbers from a ruler that may have moved silently. The anchor process answers the missing question: which of the two moved, the product or the judge, and the verdict comes back as one of none, system, or judge before the team acts on a dashboard number. The calibration discipline of [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|anchor-set calibration and trace visibility]] handles shadow mode, flip direction, and confusion matrices before adoption; the new mechanism adds the continuous statistical attribution on top of that gate-and-calibration ladder.

The naive alternative fails loudly: a rolling z-test at alpha 0.05 false-alarms on 75% of drift-free streams, and a carefully calibrated Page-Hinkley detector holds its false-alarm budget but detects the real lenient bump only 8% of the time. The anchor construction needs k approximately 200 for the subtle bump, because the anchor process fires on the systematic component, not the per-item noise. The strict-prompt change, which genuinely contaminates the main monitor, is correctly attributed on 110 of 120 runs at guard width 300, and the summary domain with the larger shift reaches perfect 240/240 attribution.

Re-score a small fixed human-labeled anchor set at a steady interleave, provision the anchor process to out-run the main monitor, and never act on a drift alarm without the e-process verdict.

## Where it comes from

- [[notes-on-who-drifted-the-system-or-the-judge-anytime-valid-attribution-in-llm-evaluation-pipelines|Who Drifted: the System or the Judge? Anytime-Valid Attribution in LLM Evaluation Pipelines]]

## What this builds on

- [[a-judge-gate-must-treat-a-provider-refresh-as-a-new-instrument|A judge gate must treat a provider refresh as a new instrument]]
- [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|Anchor-set calibration and trace visibility together catch judge drift]]
