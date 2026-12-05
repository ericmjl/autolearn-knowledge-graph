---
type: "source-note"
title: "Notes on: The Evaluation Crisis:Why Nobody Actually KnowsIf Their LLM Is Getting Better"
raw: "the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better"
url: "https://www.theaiproductmarketer.com/post/the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better"
created_at: "2026-12-01T13:01:14Z"
updated_at: "2026-12-01T13:01:14Z"
created: "2026-12-01T13:01:14Z"
date: "2026-12-01"
---
- Archived full text: [[the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better|Full archived text, with credits]]
- Link: <https://www.theaiproductmarketer.com/post/the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better>

## What it says

According to the article, LLM teams chase an evaluation crisis: synthetic benchmark suites, BLEU/ROUGE-style metrics, and unversioned eval sets measure the wrong things, so teams ship degraded changes and feel fine. The fix is the SCORE framework: segmented eval suites, contamination control via holdout rotation (30% sealed, 90-day rotation), online production signals, multi-reference golden sets, and ensemble LLM-as-judge with explicit rubrics, built as an eval pyramid with deterministic tests at the bottom and online satisfaction signals at the top.

## Claims drawn from this source

- **84% of LLM teams rely on benchmarks not derived from production traffic.** The article cites Hamel Husain's 2025 survey, Braintrust report, and practitioner interviews: 84% rely primarily on benchmark suites not derived from production traffic, 61% ship changes that degrade user satisfaction despite passing internal evals, and traffic-derived golden sets give 2.3x higher eval-to-prod alignment.
- **Eval sets become contaminated as training signals.** Every time a team looks at failing eval cases and updates the prompt, the eval set loses signal; over six months a team can have inadvertently tuned its prompt to pass its specific eval set, so the suite trends upward while user feedback stays flat or degrades.
- **The SCORE framework has five disciplines.** Segmented eval suites, Contamination control via holdout rotation, Online signals from production traffic, Reference diversity in golden sets (at least high-quality and borderline references), and Ensemble judgment with three LLM judges and majority vote over explicit rubrics.
- **Holdout rotation: 30% sealed for 90 days.** Maintain three pools: Active (daily evaluation), Holdout (sealed, never viewed or targeted), and fresh cases from traffic; every 90 days a fraction of Holdout rotates into Active and new traffic cases enter Holdout. The gap between active and holdout scores directly measures accumulated eval-set overfitting.
- **Stratify traffic sampling with a 15% floor.** Uniform volume sampling over-represents common query types and under-represents rare high-stakes categories; stratified sampling with at minimum 15% of each meaningful query category in the eval set captures the failures that matter most.
- **The eval pyramid runs fast deterministic tests at the bottom and online satisfaction at the top.** Layer 1: exact-match/regex/schema unit tests per commit. Layer 2: 3-judge LLM-as-judge on segmented active set per model/prompt change. Layer 3: domain-expert human eval on holdout on rotation schedule. Layer 4: online signals (session continuation, follow-up rate, escalation, task completion) over days to weeks.
- **Model upgrades pass only through explicit gates.** A gate requires no segment regressing more than 3 points on the active pool and shadow traffic online signals within 5% of baseline; 'evals look good' is not a gate.

## Entities mentioned

- [[Entities/Concept/eval-pyramid|Eval pyramid]] (Concept)
- [[Entities/Concept/evaluation-crisis|Evaluation crisis]] (Concept)
- [[Entities/Concept/score|score]] (Concept)
- [[Entities/Method/holdout-rotation|Holdout rotation]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Paper/braintrust-report|Braintrust report]] (Paper)
- [[Entities/Paper/hamel-husain-s-2025-survey|Hamel Husain's 2025 survey]] (Paper)
- [[Entities/Organization/braintrust|Braintrust]] (Organization)
- [[Entities/Person/hamel-husain|Hamel Husain]] (Person)
