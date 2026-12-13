---
type: "evergreen"
title: "The shape of the run detects regressions before any judge can"
created_at: "2026-12-13T22:15:28Z"
updated_at: "2026-12-13T22:15:28Z"
inputs: ["notes-on-detecting-quality-regressions", "anchor-set-calibration-and-trace-visibility-together-catch-judge-drift"]
provenance_urls: ["https://menuagentic.com/operations/evaluation-and-observability/quality-regression-detection/", "https://qaskills.sh/blog/llm-eval-judge-model-drift-detection", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What sample size and cadence does strategic sampling of traces need before judge drift is statistically distinguishable from ordinary traffic variance?"]
---

# The shape of the run detects regressions before any judge can

Agent synthesis

The shape of the run moves hours before any judged metric can react, and judged evaluation is the confirmation step, not the detector. A five-point drop from a 90% base needs about one thousand four hundred scored runs for power at 0.80, which is a fortnight at a 5% judging rate and a day at 100%. Trajectory statistics need no labels and carry no such cost.

Steps per run, with the tail watched rather than the mean, the fraction of runs that hit the step cap, per-tool error rate, retry rate, termination-reason mix, context length at the final turn, and refusal and clarification rate all live in the traces you already emit; the step-cap rate is the single most informative number on that list. Invariants sit next to them: a structured-output validation failure is a bug, a loop of the same tool with the same arguments three times in one run is never legitimate, a citation whose chunk was not in the context means the model invented provenance, and a policy gate that stops firing usually means the agent stopped attempting the action. Invariants need no baseline, so they gate CI before production sees the change, while the statistics monitor.

According to [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|the sampled note]], a frozen anchor set freezes inputs, candidate outputs, context, and adjudicated labels, the old and candidate judges run on the identical records, and label flips and per-slice agreement are measured against a predeclared tolerance before adoption, with a sentinel job re-running the frozen subset even when no commit happened. In [[notes-on-detecting-quality-regressions|the new source]], the trace layer tells you which queries to pull, and a confirmation run happens only after the band breaks. One control system, not two dashboards: the shape of the run is the alarm, and the anchor set is the measurement that attributes the alarm. Judging the runs that hit the step cap, rather than a random slice, concentrates the judge where the anomaly lives; pairwise against the previous version, pinned and versioned, scored on the trajectory as well as the answer, with a standing human sample in the queue, that confirmation turns into a calibration rather than a re-score that re-drifts.

Production statistics confound the system changing with the traffic changing: a Monday spike in step count might be a regression or a new customer with longer documents. In [[notes-on-detecting-quality-regressions|the new source]], the instrument that separates the two is a canary suite of twenty to fifty representative tasks, run hourly or daily against the live stack, asserting invariants and band membership rather than exact output, and carrying an adversarial slice of injection attempts on the same cadence; it is the only instrument that sees a provider update, an MCP description change, or an index re-embed the same day. Every alert then names the prompt, tool-schema, model, index, and retrieval versions, the first response is to pin and roll back rather than debug, and each confirmed regression closes back into the offline eval set so the practice compounds instead of merely repeating. Start with three numbers: step-cap rate, per-tool error rate, and termination-reason mix, banded over fourteen days and segmented by tenant, entry point, and agent version.

## Where it comes from

- [[notes-on-detecting-quality-regressions|Detecting Quality Regressions]]

## What this builds on

- [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|Anchor-set calibration and trace visibility together catch judge drift]]
