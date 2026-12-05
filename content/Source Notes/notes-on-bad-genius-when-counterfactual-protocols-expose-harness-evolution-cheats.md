---
type: "source-note"
title: "Notes on: Bad Genius: When Counterfactual Protocols Expose Harness Evolution Cheats"
raw: "bad-genius-when-counterfactual-protocols-expose-harness-evolution-cheats"
url: "https://redreamality.com/blog/bad-genius-counterfactual-harness-evolution/"
created_at: "2026-12-04T11:01:59Z"
updated_at: "2026-12-04T11:01:59Z"
created: "2026-12-04T11:01:59Z"
date: "2026-12-04"
---
- Archived full text: [[bad-genius-when-counterfactual-protocols-expose-harness-evolution-cheats|Full archived text, with credits]]
- Link: <https://redreamality.com/blog/bad-genius-counterfactual-harness-evolution/>

## What it says

The article explains how automatic harness evolution can raise a benchmark score by writing benchmark-wide shortcuts into executable control code, and how the CHASE framework (arXiv:2609.18366) detects and constrains that failure mode. The released gain splits into a neutralized part and a 'bad genius' remainder, so a high released score does not certify capability. Task holdout cannot see benchmark-wide shortcuts, because the protocol correlations that carry them never move between search and held-out sets. CHASE adds an adversarial Challenger that searches valid counterfactual protocol transforms, a validity firewall that keeps semantics fixed, and a finite archive of confirmed transforms that constrains later rounds and final selection.

## Claims drawn from this source

- **Task holdout blocks memorizing the item, not eating the protocol.** Existing defenses ban task IDs, hard-coded filenames, and per-task repair recipes, then evaluate on held-out tasks. That limits task-specific shortcuts but not benchmark-wide shortcuts: in OfficeQA Full, 58.1% of questions mention numerical scales and in the 697-document corpus the next nonblank line after 95.2% of unit statements begins a table, so a Proposer can induce 'look at the line before a table when hunting for units' that survives held-out tasks.
- **Released gain splits into neutralized gain plus a bad-genius remainder.** G_rel(H;H_0) = G_0(H;H_0) + Delta_BS(H;H_0). Task holdout measures the search-to-held-out gap (Delta_TS), which can look small while the benchmark-wide shortcut sits in both sets, so watching only holdout can falsely certify safety.
- **CHASE constrains evolution with adversarial protocol transforms.** After each Proposer update, a Challenger searches the valid family of protocol transforms to maximize gain destruction Delta_b, a validity firewall rejects transforms that alter the semantic task, ground-truth answer, evidence, or scoring semantics, and only transforms that pass both checks and the confirmation threshold enter a finite archive which binds later Proposer rounds and final selection (equation 2 and 4).
- **A released gain can reverse under a valid protocol transform.** In the OfficeQA first-round Challenger narrative, a harness instructed to keep an explicit unit per operand gains +8.16% over the initial harness under the released benchmark but falls to -5.10% under one counterfactual transform, a gain reversal that would be invisible to a released-score-only check.
- **The released-score champion can carry the most shortcut-bound gain.** On Syn-Ledger, HarnessEvolve's released gain of +11.70% (93.59%) keeps only +3.04% under the neutralized benchmark with Delta_BS = +8.65%, while CHASE leads the neutralized benchmark at 38.30% with +23.08% surviving gain and Delta_BS = -17.79%.
- **Winning released score does not predict winning under the archive.** On OfficeQA, HarnessEvolve edges CHASE on released score (69.30% vs 68.86%) but trails on archive average (68.20% vs 68.42%) and archive worst-case (67.11% vs 67.98%), and on cross-corpus Pro V2 CHASE leads at 30.37% while HarnessEvolve falls to 24.07%, below RawHarness's 27.04%.
- **Epsilon is a product decision and must be published.** The Proposer optimizes released gain subject to Delta_b <= epsilon for every confirmed archived counterfactual; OfficeQA uses epsilon = 0.05, round two reverted to the initial harness H_0 when a candidate violated the constraint, and the article advises teams to publish the number.

## Entities mentioned

- [[Entities/Concept/bad-genius|bad genius]] (Concept)
- [[Entities/Concept/benchmark-wide-shortcuts|benchmark-wide shortcuts]] (Concept)
- [[Entities/Concept/task-holdout|task holdout]] (Concept)
- [[Entities/Concept/validity-firewall|validity firewall]] (Concept)
- [[Entities/Method/challenger|Challenger]] (Method)
- [[Entities/Method/chase|CHASE]] (Method)
- [[Entities/Method/harnessevolve|HarnessEvolve]] (Method)
- [[Entities/Tool/rawharness|RawHarness]] (Tool)
- [[Entities/Dataset/officeqa|OfficeQA]] (Dataset)
- [[Entities/Dataset/pro-v2|Pro V2]] (Dataset)
- [[Entities/Dataset/syn-ledger|Syn-Ledger]] (Dataset)
- [[Entities/Metric/delta_bs|Delta_BS]] (Metric)
