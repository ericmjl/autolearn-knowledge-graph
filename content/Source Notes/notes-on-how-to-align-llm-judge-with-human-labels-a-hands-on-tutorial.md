---
type: "source-note"
title: "Notes on: How to align LLM judge with human labels: a hands-on tutorial"
raw: "how-to-align-llm-judge-with-human-labels-a-hands-on-tutorial"
url: "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels"
created_at: "2026-11-30T03:01:52Z"
updated_at: "2026-11-30T03:01:52Z"
created: "2026-11-30T03:01:52Z"
date: "2026-11-30"
---
- Archived full text: [[how-to-align-llm-judge-with-human-labels-a-hands-on-tutorial|Full archived text, with credits]]
- Link: <https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels>

## What it says

The tutorial walks through building an LLM-as-a-judge that aligns with human labeling, using code-review quality as the running example. The workflow: define the criteria by manually labeling a representative sample (~30-50 examples) as ground truth, write an evaluation prompt, score the judge against human labels with classification metrics, iterate the prompt until the judge aligns, then verify across models and hold-out data, and finally monitor and recalibrate as the product evolves. Its concrete demo went from 67% agreement on a basic prompt to 96% accuracy / 92% recall after refining criteria, and to 98% accuracy with one added instruction to explain reasoning. The closing learnings stress multiple specialized judges, the prompt and model tuned together, consistent repeatable outputs, and continuous monitoring.

## Claims drawn from this source

- **An LLM judge should scale human expertise, not replace it.** Start by labeling a representative sample yourself; this clarifies what quality means and provides the criteria for the evaluation prompt.
- **Labeling the sample, not the model, is the primary ground-truth work.** Start with 30-50 examples, label them as you would judge them, and treat your own labels as the target.
- **Binary or few-class labels work; arbitrary numeric scales do not.** Arbitrary numeric scales such as 1-10 rarely work well; binary or a few classes keep judgments consistent and interpretable.
- **Simpler prompts underperform; refined explicit criteria fix the gap.** A basic 'GOOD/BAD' prompt agreed with experts on only 67% of labels; a more detailed prompt reaching 96% accuracy and 92% recall left only two misclassified reviews.
- **Adding one line to explain reasoning lifts accuracy.** Appending 'Always explain your reasoning' to the same prompt boosted performance to 98% accuracy with a single error across the dataset.
- **Prompt and model must be tuned together.** Re-running the same prompt on a cheaper model (GPT-3.5 Turbo) dropped performance well below GPT-4o mini, showing the gap is not just prompt wording but model plus prompt.
- **Split the criteria into multiple small judges.** Instead of one all-encompassing evaluator, use separate judges per behavior, for example one for tone and another for actionability.
- **A judge needs a held-out dataset and continuous recalibration.** Reserve a small hold-out dataset for the final evaluation; an LLM judge behaves like a lightweight ML system that benefits from ongoing monitoring and periodic recalibration as the product evolves.

## Entities mentioned

- [[Entities/Concept/code-review-quality|code-review quality]] (Concept)
- [[Entities/Concept/human-labels|Human labels]] (Concept)
- [[Entities/Concept/one-all-encompassing-evaluator|one all-encompassing evaluator]] (Concept)
- [[Entities/Method/always-explain-your-reasoning|Always explain your reasoning]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/multiple-small-judges|multiple small judges]] (Method)
- [[Entities/Tool/gpt-3.5-turbo|GPT-3.5 Turbo]] (Tool)
- [[Entities/Tool/gpt-4o-mini|GPT-4o-mini]] (Tool)
- [[Entities/Dataset/hold-out-dataset|hold-out dataset]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
