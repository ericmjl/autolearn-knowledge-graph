---
type: "source-note"
title: "Notes on: GitHub - regulusv/agentic-gtheory"
raw: "github-regulusv-agentic-gtheory"
url: "https://github.com/regulusv/agentic-gtheory"
created_at: "2026-12-31T20:01:46Z"
updated_at: "2026-12-31T20:01:46Z"
---

# Notes on: GitHub - regulusv/agentic-gtheory

- Source: [[github-regulusv-agentic-gtheory]]
- Link: <https://github.com/regulusv/agentic-gtheory>

## What it says

The agentic-gtheory repo decomposes agent benchmark score variance using Generalizability Theory and forecasts benchmark size via a Decision Study. It estimates how much of the variance in agent tool-use benchmark scores comes from the Model, Task, Skill, and Judge facets, then projects how many tasks, skills, or judges a benchmark needs to reach a target dependability. It runs end-to-end on synthetic data with a known variance structure and on pre-computed ToolBench trajectories, with a logit-scale GLMM and an ANOVA-EMS baseline.

## Claims drawn from this source

- **Variance decomposition attributes agent benchmark variance to Model, Task, Skill, and Judge facets.** The pipeline estimates how much of the variance in agent benchmark scores is attributable to the Model, Task, Skill, and Judge facets using Generalizability Theory.
- **A D-Study forecasts benchmark size for a target dependability.** After the G-Study, a Decision Study (D-Study) runs dependability Phi versus number of tasks for n_s in {1, 3, 5}, output as fig2_dstudy.png and a Table 1 of variance components.
- **The GLMM reads variance components on the logit scale.** The GLMM reads variance components on the logit scale with no separate residual term; Bernoulli sampling variance is the implicit residual. ANOVA-EMS is an outcome-as-continuous baseline the paper critiques, used only for the per-domain Figure 1.
- **Reproduction uses pre-computed ToolBench trajectories with no model API calls.** Reproduction data comes from the ToolBench repo's Google Drive; the evaluated models (p facet) are pre-computed trajectories for multiple model x method directories. Validate parsing with no API calls via scripts/build_real.py --dry-run.
- **Judge grading is the one step needing an API key.** Add judge id(s) to real.judges in config.yaml and implement the _call_judge provider call in src/annotate_judge.py; that is the only key the project requires. Judge grading is cached.
- **Method stays as a facet only when enabled.** config.yaml:real.method_filter keeps a single inference method (default dfs) so the model x task design stays clean; set it to null to model method as an extra facet.
- **Quickstart runs the full pipeline on synthetic data in under three minutes.** scripts/run_all.sh reproduces the full pipeline end-to-end on synthetic data with a known variance structure; NUTS sampling dominates the runtime, expected under ~3 minutes on a laptop CPU.
