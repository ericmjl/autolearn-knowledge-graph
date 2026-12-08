---
type: "source-note"
title: "Notes on: Auditing and Repairing LLM-as-Judge Failures in a Production Text-to-SQL Pipeline"
raw: "auditing-and-repairing-llm-as-judge-failures-in-a-production-text-to-sql-pipeline"
url: "https://arxiv.org/html/2609.30290"
created_at: "2026-12-08T08:02:43Z"
updated_at: "2026-12-08T08:02:43Z"
---

# Notes on: Auditing and Repairing LLM-as-Judge Failures in a Production Text-to-SQL Pipeline

- Source: [[auditing-and-repairing-llm-as-judge-failures-in-a-production-text-to-sql-pipeline]]
- Link: <https://arxiv.org/html/2609.30290>

## What it says

The authors audit a production LLM-as-judge in a four-stage text-to-SQL pipeline (SynCA) that gates an analyst-assist tool. The deployed gpt-4o-mini judge agrees with two-author human gold at only Cohen's kappa 0.04 on a disagreement-enriched 234-question set and 0.42 on a uniform-random 200-question spot-check, over-flagging 77.1% of human-faithful cases, almost all via a single mechanism they call Grade-Hallucination. They replace it with a self-hosted Qwen3.6-27B judge (kappa 0.72, about 1/300 the per-call cost of Claude Opus 4.7 at 0.71) and add 3-strong unanimity routing for high-stakes runs (kappa 0.79 at 89.7% auto-coverage). The same audit recipe applied out-of-domain flags 25.5% of BIRD-financial's expert-authored gold SQLs as candidate issues.

## Claims drawn from this source

- **The production judge was nearly at chance on flagged cases.** Two authors re-evaluated 234 questions drawn primarily from the judge's flagged set; gpt-4o-mini reached kappa 0.04 [-0.02, 0.09] on that conditional cut, versus 0.42 [0.24, 0.58] on a uniform-random 200-question spot-check.
- **Grade-Hallucination drove most over-flags.** The judge saw 'E', 'z', or 'None' rows in a result preview, recalled a canonical {A,B,C,D} set, and flagged SQL for 'including invalid grades' that the question never asked it to exclude; over-flagging hits 77.1% of human-faithful cases in the enriched set.
- **Prompt engineering could not close the gap.** A four-variant sweep on gpt-4o-mini flipped every variant from over-flagging to under-flagging and left the gap to Qwen's 0.72 open; the no-preview variant was best, raising kappa from 0.04 to 0.37 by removing the offending input rather than asking the model to ignore it.
- **A self-hosted judge matched closed-frontier agreement at ~1/300 the cost.** Qwen3.6-27B reached kappa 0.72 [0.59, 0.83] versus Claude Opus 4.7's 0.71 [0.57, 0.83] on the 234-set, and about 0.94 vs 0.93 on the 200-spot-check, at roughly $0.10 per 1k questions versus Opus's $30.
- **Weak-plus-strong pairing degraded agreement.** Pairing the production gpt-4o-mini with gpt-5.4-mini dropped kappa to 0.57 versus 0.63 for gpt-5.4-mini alone, because 142 of the 154 disagreement cases were won by the calibrated member and the rest by weak-judge noise.
- **Unanimity routing over three strong judges reached kappa 0.79.** With three competent, decorrelated judges, unanimity routing auto-decides on 89.7% of cases at kappa 0.79 [0.64, 0.90], and the gain is an abstention effect, not a better single judge.
- **A disagreement-win split diagnoses whether ensembling helps.** A 142-12 win split signals weak-judge noise and ensembling hurts; a 12-7 split signals genuinely hard cases; the 3-strong unanimity rule is the recommended operating point (kappa 0.79 at 89.7% auto-coverage).
- **Calibration must be reported on both cuts.** A number from the disagreement-enriched set is conditional on the production judge having flagged the question; the 200-question uniform-random spot-check is closer to typical deployment and supports the 90.6% population faithful-rate estimate, distinct from the 84.3% Qwen-raw operational rate.
