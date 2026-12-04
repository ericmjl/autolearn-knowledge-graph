---
title: "CHASE"
---

CHASE is a method that credits harness gain by pairing a Proposer that edits a harness around a fixed model with a Challenger that searches executable protocol transforms, while a validity firewall rejects transforms that alter the semantic task, ground truth, or scoring.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]] — "CHASE operationalizes the credit rule: a Proposer edits the harness around a fixed model, a Challenger searches executable protocol transforms to maximize gain destruction"
- [[Evergreen Notes/held-out-gains-need-both-protocol-stress-and-a-reliability-tail|Held-out gains need both protocol stress and a reliability tail]] — "while CHASE keeps 10.48 of its 11.43-point gain"

## Relations

- evaluated on [[Entities/Dataset/officeqa|OfficeQA]] — "On OfficeQA, HarnessEvolve edges CHASE on released score (69.30% vs 68.86%) but trails on archive average (68.20% vs 68.42%)" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- evaluated on [[Entities/Dataset/swe-bench-pro-v2|SWE-Bench Pro V2]] — "on SWE-Bench Pro V2, changing issue formatting and tool-output field order drops HarnessEvolve's gain from 8.57 to 3.81 points, while CHASE keeps 10.48 of its 11.43-point gain" ([[Evergreen Notes/held-out-gains-need-both-protocol-stress-and-a-reliability-tail|Held-out gains need both protocol stress and a reliability tail]])
- evaluated on [[Entities/Dataset/syn-ledger|Syn-Ledger]] — "On Syn-Ledger, HarnessEvolve's released gain of +11.70% (93.59%) keeps only +3.04% under the neutralized benchmark, with Delta_BS +8.65%, while CHASE leads the neutralized benchmark at 38.30%" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- improves on [[Entities/Method/harnessevolve|HarnessEvolve]] — "On Syn-Ledger, HarnessEvolve's released gain of +11.70% (93.59%) keeps only +3.04% under the neutralized benchmark, with Delta_BS +8.65%, while CHASE leads the neutralized benchmark at 38.30% with +23.08% surviving gain and Delta_BS -17.79%" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- improves on [[Entities/Method/harnessevolve|HarnessEvolve]] — "on SWE-Bench Pro V2, changing issue formatting and tool-output field order drops HarnessEvolve's gain from 8.57 to 3.81 points, while CHASE keeps 10.48 of its 11.43-point gain" ([[Evergreen Notes/held-out-gains-need-both-protocol-stress-and-a-reliability-tail|Held-out gains need both protocol stress and a reliability tail]])
- measured by [[Entities/Metric/delta_bs|Delta_BS]] — "while CHASE leads the neutralized benchmark at 38.30% with +23.08% surviving gain and Delta_BS -17.79%" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- contrasts with [[Entities/Method/harnessevolve|HarnessEvolve]] — "On OfficeQA, HarnessEvolve edges CHASE on released score (69.30% vs 68.86%) but trails on archive average (68.20% vs 68.42%)" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- has part [[Entities/Method/challenger|Challenger]] — "CHASE operationalizes the credit rule: a Proposer edits the harness around a fixed model, a Challenger searches executable protocol transforms to maximize gain destruction" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- has part [[Entities/Concept/proposer|Proposer]] — "CHASE operationalizes the credit rule: a Proposer edits the harness around a fixed model, a Challenger searches executable protocol transforms to maximize gain destruction" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])
- has part [[Entities/Concept/validity-firewall|validity firewall]] — "CHASE operationalizes the credit rule: a Proposer edits the harness around a fixed model, a Challenger searches executable protocol transforms to maximize gain destruction, a validity firewall rejects any transform that alters the semantic task, ground truth, or scoring" ([[Evergreen Notes/credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
