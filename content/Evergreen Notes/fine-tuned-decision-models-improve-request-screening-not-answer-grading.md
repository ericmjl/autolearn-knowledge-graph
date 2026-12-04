---
type: "evergreen"
title: "Fine-tuned decision models improve request screening, not answer grading"
created_at: "2026-12-04T00:04:35Z"
updated_at: "2026-12-04T00:04:35Z"
inputs: ["notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust", "tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores"]
provenance_urls: ["https://www.braintrust.dev/evals/evaling-decision-models-risk-harm-classification", "https://hamel.dev/blog/posts/decision-model-evals/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do threshold-tuned decision-model classifiers compare against LLM judges for agent evals, and where does the cost crossover happen?"]
links: [{"to": "tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores", "rel": "extends", "why": "Note A explicitly builds on Note B’s threshold/calibration lesson and adds a new scope condition: request-tuned fine-tunes cannot be treated as covering answer grading."}]
created: "2026-12-04T00:04:35Z"
date: "2026-12-04"
---
Agent synthesis

Fine-tuning a decision model buys real gains on the task it was trained on and nothing, or worse, on adjacent tasks: request screening can improve 8.5 F2 points while answer grading stays flat or degrades, so narrow checks must clear their own thresholds and calibration per task type.

The mechanism is asymmetric evidence. Request-harm F2 and answer-harm F2 are different judgments, and small LoRA fine-tunes move one without moving the other. Braintrust fine-tuned Qwen3.5-4B on 4,000 human-labeled Aegis examples: WildGuardTest request-harm F2 rose from 80.7% to 89.2%, surviving Holm correction, while answer-harm F2 stayed at 71.2%. A synthetic-data fine-tune showed the opposite tradeoff: XSTest request F2 rose from 84.4% to 90.7%, but answer-harm fell from 71.2% to 65.9% and false alarms on safe answers jumped from 375 to 556 of 1,403. Refusal-detection accuracy fell in both fine-tunes, from 91.0% to 84.7% (Aegis) and 79.2% (synthetic). On an unseen Aegis split, the Aegis fine-tune cut missed unsafe exchanges from 196 to 69 while safe exchanges wrongly flagged rose from 106 to 134.

The cost context from the same eval locates the crossover. Jev tops the table at 82.5% answer-harm F2 for about $0.44 per 10,000 checks, roughly $44 per million answers, while GPT-6 Luna standard API scores 78.1% for more than $0.90. According to the existing decision-model note, tuned thresholds and calibration, not the default 0.50, keep narrow binary judges trustworthy; the new evidence extends the same lesson one level deeper: a fine-tune tuned for requests must never be quoted as if it covered answers.

Treat request screening, answer screening, and refusal detection as separate eval tasks with separate thresholds, calibration, and fine-tuning evidence. Measure each on unseen data, and only then let a cheap decision model stand in for an LLM judge.

## Where it comes from

- [[notes-on-evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Evaling decision models for risk and harm classification - Evals - Braintrust]]

## What this builds on

- [[tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]]

## How it relates

- Extends [[tune-decision-model-thresholds-and-calibration-before-trusting-eval-scores|Tune decision-model thresholds and calibration before trusting eval scores]]: Note A explicitly builds on Note B’s threshold/calibration lesson and adds a new scope condition: request-tuned fine-tunes cannot be treated as covering answer grading.

## Entities mentioned

- [[Entities/Concept/answer-grading|answer grading]] (Concept)
- [[Entities/Concept/request-screening|request screening]] (Concept)
- [[Entities/Method/lora|LoRA]] (Method)
- [[Entities/Tool/gpt-5.6-luna|GPT-5.6 Luna]] (Tool)
- [[Entities/Tool/jev|Jev]] (Tool)
- [[Entities/Tool/qwen3.5-4b|Qwen3.5-4B]] (Tool)
- [[Entities/Dataset/aegis|Aegis]] (Dataset)
- [[Entities/Dataset/wildguardtest|WildGuardTest]] (Dataset)
- [[Entities/Dataset/xstest|XSTest]] (Dataset)
- [[Entities/Metric/f2|F2]] (Metric)
- [[Entities/Metric/refusal-detection-accuracy|refusal-detection accuracy]] (Metric)
- [[Entities/Organization/braintrust|Braintrust]] (Organization)
