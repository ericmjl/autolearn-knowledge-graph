---
title: "kappa"
---

Kappa is a chance-corrected agreement measure used to calibrate LLM judges and size calibration sets, with kappa >= 0.70 for substantial agreement and kappa >= 0.80 for strong agreement.

**Type:** Method  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]] — "gives kappa 0.78 on 50 examples"
- [[Source Notes/notes-on-a-practitioner-s-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock-aws-builder-center|Notes on: A Practitioner's Guide to LLM-as-a-Judge Calibration on Amazon Bedrock \| AWS Builder Center]] — "inter-annotator agreement at kappa >= 0.70"
- [[Source Notes/notes-on-calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory|Notes on: Calibration set size for LLM-as-judge: when 50 traces is enough and when 200 is mandatory]] — "50 stratified traces usually pin Cohen's kappa to within a bootstrap interval of about plus or minus 0.10 to 0.15."
- [[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]] — "with kappa 0.31"
- [[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]] — "the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511"

## Relations

- depends on [[Entities/Concept/chance-correction-denominator|chance-correction denominator]] — "The mechanism is the chance-correction denominator. Cohen's kappa is (p_o - p_e)/(1 - p_e), and p_e is a function of the label marginals." ([[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]])
- contrasts with [[Entities/Metric/exact-match|exact match]] — "the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511" ([[Source Notes/notes-on-reliability-without-validity-a-systematic-large-scale-evaluation-of-llm-as-a-judge-models|Notes on: Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias]])
- contrasts with [[Entities/Metric/interval-width|interval width]] — "interval width instead of the kappa point estimate as the number to watch" ([[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]])
- measures [[Entities/Method/balanced-binary-criteria|balanced binary criteria]] — "decomposing the same traces into three balanced binary criteria gives kappa 0.78 on 50 examples" ([[Evergreen Notes/judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]])
- measures [[Entities/Tool/gpt-4|GPT-4]] — "a GPT-4 judge over-rewarding GPT-4 outputs scored 50 production outputs with kappa 0.31 against a human expert" ([[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
