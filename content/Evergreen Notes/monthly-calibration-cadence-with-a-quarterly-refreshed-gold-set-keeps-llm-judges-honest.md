---
type: "evergreen"
title: "Calibration cadence and snapshot pinning keep LLM judges honest over time"
created_at: "2026-11-25T11:01:49Z"
updated_at: "2026-12-02T00:04:11Z"
inputs: ["notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co"]
provenance_urls: ["https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["How often should claim-level faithfulness judges be re-validated, and what does the literature say about re-validation cadence?", "How often must a calibrated LLM judge be re-checked in production, and what does the cheapest reliable re-check cadence look like?"]
links: [{"to": "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "rel": "contradicts", "why": "A explicitly rejects Cohen's kappa for agreement, while B prescribes Cohen's kappa for chance-correction."}]
created: "2026-11-25T11:01:49Z"
date: "2026-11-25"
---
Agent synthesis

Calibration is a permanent cadence discipline, not a launch-day check, because an LLM judge drifts on its own clock independently of the candidate clock and every dashboard line flattens the two. The mechanism has two clocks: the candidate clock ticks on prompt edits, RAG index rebuilds, and model-pin rotations, while the judge clock ticks on vendor behavioral refreshes that ship without a version bump, providers treating quality improvements to production aliases as non-breaking. A 4.2 in January and a 4.4 in March are two differently trained judges about two differently iterated candidates, not a real improvement, and judge drift is directional rather than zero-mean noise: self-preference (familiar-looking text scores higher), family bias (own-family outputs score higher), and positional/length biases all re-weight at once on an upgrade, with no vendor changelog describing what moved. The failure mode that matters most is the phantom win: a judge upgrade plus rising scores gets treated as confirmation of the week's prompt change and ships, only to surface as user complaints months later.

The Future AGI guide supplies the cadence: a monthly calibration run over a 200-to-500-trace human gold-set, Cohen's kappa tracked and alerted against a 0.6 bar, and a quarterly refresh that replaces the stalest 100-to-200 entries with fresh production traces, because a judge tuned once and reused next quarter measures a changed instrument. The drift source adds the operational layer: pin judges by snapshot ID, not alias; record judge metadata (model ID with snapshot date, temperature, decoding parameters, rubric version hash, few-shot examples) as a first-class column and refuse to write score rows without it; re-pin in parallel, banking high-agreement categories and freezing low-agreement ones as drift zones; and run a different-family or different-provider judge over a fixed stratified sample weekly, with threshold-based alerting, above the floor keep shipping, below the floor freeze eval-driven decisions until triage completes. Agreement should use Gwet's AC2 or Spearman and Kendall rank correlations, not Cohen's kappa or Krippendorff's alpha, which misbehave on skewed production distributions, and every disagreement should be read as a trace: the rubric is ambiguous, one judge carries a bias the other lacks, or the trace sits on a genuine boundary that needs human review.

Together the two inputs say that calibration is a permanent, layered practice with a floor: the monthly gold-set run says whether the judge still agrees with human labels, the weekly independent-judge re-check says whether it still tracks the same thing, and the frozen sets from the reference-set note make drift detectable independently of traffic shift. A dashboard number that moves after a judge refresh is evidence the ruler moved, not that the candidate improved. When a judge refresh coincides with score movement in either direction, rerun calibration before trusting the delta (see: calibrated judges, not trusted ones, keep evaluation honest).

## Where it comes from

- [[notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]]
- [[notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]

## How it relates

- Contradicts [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]: A explicitly rejects Cohen's kappa for agreement, while B prescribes Cohen's kappa for chance-correction.

## Entities mentioned

- [[Entities/Concept/judge-drift|judge drift]] (Concept)
- [[Entities/Concept/phantom-win|phantom win]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/monthly-calibration-run|monthly calibration run]] (Method)
- [[Entities/Method/quarterly-refresh|quarterly refresh]] (Method)
- [[Entities/Dataset/human-gold-set|human gold-set]] (Dataset)
- [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] (Metric)
- [[Entities/Metric/gwet-s-ac2|Gwet's AC2]] (Metric)
- [[Entities/Paper/future-agi-guide|Future AGI guide]] (Paper)
