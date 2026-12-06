---
type: "evergreen"
title: "Anchor-set calibration and trace visibility together catch judge drift"
created_at: "2026-12-06T18:08:33Z"
updated_at: "2026-12-06T18:08:33Z"
inputs: ["notes-on-llm-eval-judge-model-drift-detection-build-a-control-system-you-can-trust-qaskills-sh", "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces"]
provenance_urls: ["https://qaskills.sh/blog/llm-eval-judge-model-drift-detection", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What triggers an investigation into a suspected judge-drift trace, and how does the strategic sample threshold get set across production traffic?"]
---

# Anchor-set calibration and trace visibility together catch judge drift

Agent synthesis

Held-out anchor sets and component-level traces together catch judge drift that aggregate scores miss. The anchor set freezes inputs, candidate outputs, context, and adjudicated labels, and the old and candidate judges run on the identical records, with label flips and per-slice agreement measured against a predeclared tolerance before any adoption. A scheduled sentinel job re-runs the frozen subset even when no commit happened, because a hosted model behind a floating identifier can change its scoring behavior on its own. Per-query token counts, relevance scores per retrieved chunk, and p95 latency surface the same shift at the trace level before any aggregate metric moves (see: [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|judge drift is caught by strategic sampling over component-level traces]]).

The two halves are complementary. Traces detect movement; the anchor set attributes it to the judge rather than to the traffic. A score drop paired with a sharp per-slice move forces triage against the frozen set, not a look at the average. The re-freeze trigger comes from [[judge-calibration-re-baselines-on-judge-change-task-mix-shift-or-slice-failure|judge calibration re-baselines on judge change, task-mix shift, or slice failure]]: judge change, task-mix shift, or slice failure. The gate mechanics that make that re-freeze actionable come from [[notes-on-llm-eval-judge-model-drift-detection-build-a-control-system-you-can-trust-qaskills-sh|the new source]]: paired comparison on identical records, flip direction and confusion matrices, and shadow mode before cutover.

The synthesis is that the trace layer and the anchor layer are one control system, not two dashboards. The traces tell you which queries to pull; the anchor set answers whether the judge drifted or only the traffic moved. Read the traces for the signal, then re-score the frozen anchor set before trusting a judge whose behavior may have changed, run the sentinel job on a schedule, and keep the prior judge configuration for rollback.

## Where it comes from

- [[notes-on-llm-eval-judge-model-drift-detection-build-a-control-system-you-can-trust-qaskills-sh|LLM Eval Judge Model Drift Detection: Build a Control System You Can Trust | QASkills.sh]]

## What this builds on

- [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]
