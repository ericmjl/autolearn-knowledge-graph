---
type: "source-note"
title: "Notes on: Aggregate eval scores hid a 14-point regression in one user segment"
raw: "aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment"
url: "https://dev.to/marcuswwchen/aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment-3oe0"
created_at: "2026-12-19T15:01:57Z"
updated_at: "2026-12-19T15:01:57Z"
---

# Notes on: Aggregate eval scores hid a 14-point regression in one user segment

- Source: [[aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment]]
- Link: <https://dev.to/marcuswwchen/aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment-3oe0>

## What it says

Marcus Chen of Nexus Labs describes an agent fine-tune where the aggregate eval pass rate barely moved (87.1% to 87.4%) while one customer segment fell 14 points (91.5% to 76.6%). The fix was stratifying every eval run by customer segment, logging production calls with customer IDs, sampling the eval set stratified by customer, and gating CI on the minimum slice rather than the mean.

## Claims drawn from this source

- **An aggregate pass rate can hide a large per-segment regression.** After a LoRA fine-tune on tool-calling traces, the 1,200-case suite went from 87.1% to 87.4%, but one customer's 47-case slice dropped from 43/47 to 36/47, a 14.9-point regression, invisible because the segment was 4% of the set.
- **CI gates on the minimum segment, not the mean.** The eval_config gates on metric pass_rate with aggregate min_segment, threshold 0.85, min_cases_per_segment 20, and a segment list of refund_flow, invoice_parse, contract_review, and escalation_routing; the 14.9-point slice would have blocked the deploy.
- **Slice size sets the confidence floor.** Segments under 20 cases are flagged low-confidence and not gated on (though still printed), because a 6-case slice swings 16 points if one case flips.
- **Segments must survive into the logs.** Every production agent call is logged with the customer ID attached (via the Bifrost gateway) so slices can be reconstructed later; uniform sampling is replaced by stratified sampling with a floor per segment, because big customers dominated the set and small customers with weird formats had 5 cases each.
- **The mean assumes cases are interchangeable.** A multi-tenant product's customers each experience their own slice; a 14-point regression for one customer is a churn risk even when 39 others improve, and a single benchmark number (e.g. MMLU at 0.81) does not show the model fell apart on the questions users actually ask.
- **Min-segment gating routes blocked deploys to human review.** A blocked deploy goes to a 10-minute human review; false blocks are real (a small slice flips on a flaky case) and are accepted because shipping a 14-point regression to a paying customer costs more than a few false alarms.
- **Min-segment gating has limits.** With 40 segments the probability that at least one drops by chance on any run is high; at thousands of segments it becomes a triage burden, so segments get clustered into families and gated on instead; and a regressed slice still needs failing traces read to find why.
- **Segment definitions gate the gate.** Stratified eval is only as good as the segment definitions; the team picked the customer dimension right but missed document-length entirely for two months, so clean-looking slices can hide the real variance.
