---
type: "source-note"
title: "Notes on: Did an AI Model Upgrade Change Your Research Results? Audit Drift with Frozen Tasks and Paired Retests | WeJot Knowledge Base"
raw: "did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and"
url: "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation"
created_at: "2026-12-08T14:04:45Z"
updated_at: "2026-12-08T14:04:45Z"
---

# Notes on: Did an AI Model Upgrade Change Your Research Results? Audit Drift with Frozen Tasks and Paired Retests | WeJot Knowledge Base

- Source: [[did-an-ai-model-upgrade-change-your-research-results-audit-drift-with-frozen-tasks-and]]
- Link: <https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation>

## What it says

The WeJot drift audit guide treats an AI call after a vendor upgrade as an experiment: freeze a task set that mirrors the workflow, repeat calls on each task, compare the same tasks before and after, and decide on average quality and critical failures separately. It cites Biderman et al. on sensitivity to prompt setup and Miller on paired inference, and treats the version number as only a trigger for review.

## Claims drawn from this source

- **A single before/after comparison cannot establish model-version drift.** Biderman et al. document how sensitive results are to evaluation setup, even prompt whitespace, and single-run point estimates hide variance; two isolated runs mix version effects with sampling noise.
- **Freeze a task set drawn from real work, roughly 60% high-frequency, 25% boundary, 15% mandatory correctness or safety gates.** The central asset of the audit is a task set that stays unchanged before and after the upgrade and is paired with data version and lineage records, rather than new examples at every retest.
- **Freeze the judge too, or an apparent regression may simply be a different judge.** If another model serves as judge, freeze its model, prompt, version, and scoring examples, then manually review a sample; otherwise an apparent regression may simply be a different judge.
- **Repeat calls per task, summarize each task, and compare paired task-level differences.** The task remains the analytical unit: summarize by majority or pass rate, then run paired inference, since treating five generations of 120 tasks as 600 independent observations shrinks the standard error artificially. Miller argues for resampling answers, inference on paired task-level differences, and sizing tasks around power and the smallest meaningful difference.
- **Decide on average quality and critical failures separately.** Triage includes: within noise with no critical-failure rise means retain and monitor; a statistically clear decline inside the pre-set operating threshold means small rollout plus a rollback switch; average stable but critical-failure structure changed means stop automated use in those contexts.
- **Pre-set the release rule before seeing the new result.** The checklist requires defining the smallest meaningful difference, the maximum critical failures, and the rollback trigger before seeing the new result, plus a human exit for high-risk contexts, low-confidence outputs, judge conflicts, and abnormal errors.
- **The version number is a trigger for review, not evidence of drift.** NIST treats changes over time, fine-tuning, drift, and decay as risks needing continuing monitoring; the real question is whether the distribution of outcomes on the workflow's tasks changed, where, and whether it crosses a defensible use threshold. Leaderboards are discovery signals, not project results.
- **The method stops at outcome-level drift.** Providers may alter post-training, safety policy, infrastructure, and routing simultaneously, so the audit cannot prove one internal parameter caused the change; it identifies outcome-level drift and its limits, not the vendor's internal cause.
