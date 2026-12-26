---
type: "evergreen"
title: "Frozen anchors plus rotating pools keep trend lines while slices refresh on the domain cadence"
created_at: "2026-12-26T09:10:37Z"
updated_at: "2026-12-26T09:10:37Z"
inputs: ["notes-on-eval-set-refresh-saturation-drift-leakage-sourcex", "per-slice-mmd-turns-a-stale-set-trigger-into-a-sized-refresh"]
provenance_urls: ["https://sourcex.si/ai-data/evaluation/eval-set-refresh-cadence-saturation", "https://dev.to/gabrielanhaia/eval-set-drift-how-to-know-when-your-golden-set-went-stale-p8m", "https://what-is-rag.net/blogs/monitoring-rag-quality-production/", "https://www.shipwithjev.com/blog/judge-drift-monitoring", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["What threshold and sampling discipline keeps per-slice MMD refresh from over-refreshing slices with sparse production samples?"]
---

# Frozen anchors plus rotating pools keep trend lines while slices refresh on the domain cadence

Agent synthesis

Frozen anchors plus rotating pools keep eval trendable while slices refresh. A fixed anchor sized by power analysis carries the trend line across model generations and answers whether a score moved from the model or from the set. A rotating pool drawn from a recent window adds fresh slices on a fixed cadence, and event-driven additions feed a separately reported regression slice.

The sizing comes from the noise floor. According to [[notes-on-eval-set-refresh-saturation-drift-leakage-sourcex|the SourceX refresh guidance]], a 95% score on a 500-item binary set carries a standard error near one point, so a 94/95/96 top-three ranking cannot be trusted, and CLT-based intervals run too narrow below a few hundred items, which argues for bootstrap or Bayesian intervals on per-slice results. The per-slice MMD trigger from [[per-slice-mmd-turns-a-stale-set-trigger-into-a-sized-refresh|the per-slice MMD note]] then sizes the refresh: slices past three to five times the noise floor get thirty to fifty new items appended, not replaced.

Three probes decide what a flagged slice needs. A residual-failure error audit re-adjudicates the items every top model fails; per-stratum ceilings hide a rare-case stratum at 60% inside an aggregate of 95%, so the fix is reallocating items rather than replacing the set; and a contamination probe compares scores on items created before and after each model's training cutoff, a large gap pointing at leakage rather than saturation. The SourceX guidance sets the label bar too: the average label error rate across ten widely used test sets is at least 3.3%. Retire items with a logged reason (all models pass for N consecutive versions, a disputed gold label, or exposure outside the eval boundary), keep a reserve pool so a leakage event does not force an emergency sourcing cycle, and match the cadence to the domain: quarterly rolling additions for fast-moving support and sales workflows, annual refreshes plus event-driven additions for slow-moving finance workflows.

Keep the anchor frozen and versioned, rotate on the domain cadence, probe saturation before retiring anything, and push the refresh size to the slices that moved.

## Where it comes from

- [[notes-on-eval-set-refresh-saturation-drift-leakage-sourcex|Eval Set Refresh: Saturation, Drift, Leakage | SourceX]]

## What this builds on

- [[per-slice-mmd-turns-a-stale-set-trigger-into-a-sized-refresh|Per-slice MMD turns a stale-set trigger into a sized refresh]]
