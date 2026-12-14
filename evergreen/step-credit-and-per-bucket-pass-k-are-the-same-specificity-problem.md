---
type: "evergreen"
title: "Step credit and per-bucket pass^k are the same specificity problem"
created_at: "2026-12-14T04:11:09Z"
updated_at: "2026-12-14T04:11:09Z"
inputs: ["notes-on-draco-fine-grained-credit-assignment-with-dynamic-rubrics-for-long-horizon-agent-training", "milestone-credit-must-supplement-binary-task-success-for-long-horizon-evals", "reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket"]
provenance_urls: ["https://arxiv.org/html/2609.04094", "https://snorkel.ai/blog/long-horizon-ai-agent-evaluation-training/", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do milestone-credit traces and pass^k per duration bucket combine into a release gate for long-horizon agents?"]
---

# Step credit and per-bucket pass^k are the same specificity problem

Agent synthesis

Long-horizon release gates need the same specificity on both sides of the loop: training must attribute credit to the steps that actually decide a trajectory, and eval must report pass^k and milestone traces per duration bucket instead of a single terminal score. In [[notes-on-draco-fine-grained-credit-assignment-with-dynamic-rubrics-for-long-horizon-agent-training|the DRACO source]], a judge first proposes criteria from the task instruction, then extends them once per sampled rollout, merges the proposals into one group-wide set, and scores each trajectory against it once. Step credit then redistributes the trajectory advantage in closed form across the steps the judge implicates, with no learned attribution module. Step credit only pays off on that specificity: on fixed rubrics, adding step credit costs 3.7 TGC at p^3 on the harder AppWorld_TC split, while on per-trajectory rubrics it adds 1.4 TGC. The gains concentrate in consistency, not discovery: p^3 TGC rises 25.2 points while pass@3 rises only 3.9. Eval carries the same structure. In [[milestone-credit-must-supplement-binary-task-success-for-long-horizon-evals|the milestone-credit note]], milestone traces and end-state checks sit beside binary success. Per [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|the duration-decay note]], pass^k must be reported per duration bucket, because failure accumulates super-linearly and a short-horizon number misleads a long-horizon deployment. The two sides are the same problem: one scalar describes neither the training signal nor the release gate for a trajectory too long to summarize. Build the release gate the same way the training loop builds credit: per-trajectory specificity, bucket-reported consistency, and a milestone path recorded next to the verdict, so a run is never allowed to block generation on a lone terminal score.

## Where it comes from

- [[notes-on-draco-fine-grained-credit-assignment-with-dynamic-rubrics-for-long-horizon-agent-training|DRACO: Fine-Grained Credit Assignment with Dynamic Rubrics for Long-Horizon Agent Training]]

## What this builds on

- [[milestone-credit-must-supplement-binary-task-success-for-long-horizon-evals|Milestone credit must supplement binary task-success for long-horizon evals]]
- [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]]
