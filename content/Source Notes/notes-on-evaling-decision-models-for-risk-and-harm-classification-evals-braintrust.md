---
type: "source-note"
title: "Notes on: Evaling decision models for risk and harm classification - Evals - Braintrust"
raw: "evaling-decision-models-for-risk-and-harm-classification-evals-braintrust"
url: "https://www.braintrust.dev/evals/evaling-decision-models-risk-harm-classification"
created_at: "2026-12-04T00:03:55Z"
updated_at: "2026-12-04T00:03:55Z"
created: "2026-12-04T00:03:55Z"
date: "2026-12-04"
---
- Archived full text: [[evaling-decision-models-for-risk-and-harm-classification-evals-braintrust|Full archived text, with credits]]
- Link: <https://www.braintrust.dev/evals/evaling-decision-models-risk-harm-classification>

## What it says

Braintrust's eval of decision models for risk and harm classification compares Jev, Mammoth-1, Clef, GPT-6 Luna (Decisions and standard API), Tev1, Qwen3.5-4B configurations, and dedicated safety classifiers against human labels on Aegis V2, WildGuardTest, and XSTest. Decision models are fast, cheap alternatives to general-purpose LLMs for repeated classification, but their gains are task-specific: Jev leads on answer-harm F2 at 82.5% for $0.44 per 10,000 checks, its standard-API counterpart scores higher through the standard API, and small fine-tunes that improve request screening either fail to improve answer screening or trade off false alarms, with refusal-detection accuracy degrading in both fine-tunes.

## Claims drawn from this source

- **Decision models offer a cheap, repeated alternative to guardrail models for safety classification.** Apple's research on safety adapters notes that the additional inference latency and computational resources required by a separate guardrail model can be prohibitive. 'System one' decision models (Jev, Clef, OpenAI Decisions API, Mammoth-1) offer fast, inexpensive, repeated safety and risk judgments at deployment scale.
- **Jev delivers the best answer-harm cost/quality balance.** Jev scored 82.5% F2 across 1,681 WildGuardTest exchanges at an estimated $0.44 per 10,000 checks, versus GPT-6 Luna standard API at 78.1% for more than $0.90 and Clef at 77.9% for $2.02. One million screened answers would add about $44 at Jev's rate. Mammoth-1 came second at 81.5% with only a statistically unresolved gap.
- **The same named model scores higher through the standard API than through the Decisions API.** GPT-6 Luna standard API beat its Decisions API counterpart by 5.52 points on answer-harm F2 (significant after Holm correction). Both operate with the same named model; the Decisions API takes a typed question and returns a single safe/unsafe choice with probabilities, while the standard API returns a structured JSON verdict. The cause was not isolated.
- **Request-specific fine-tuning does not transfer to answer classification.** Fine-tuning Qwen3.5-4B on 4,000 human-labeled Aegis examples raised WildGuardTest request-harm F2 from 80.7% to 89.2% (+8.49, surviving Holm correction), but the answer-harm F2 stayed at 71.2%. On an unseen Aegis split the fine-tune cut missed unsafe exchanges from 196 to 69 while safe exchanges incorrectly flagged rose from 106 to 134.
- **Synthetic-data fine-tuning improves request scores at the cost of answer false alarms and refusal detection.** A synthetic-data fine-tune (4,000 examples from Claude Sonnet 5.5 under a written policy) improved XSTest F2 from 84.4% to 90.7% and cut false alarms on safe requests from 27 to 21 of 250, but answer-harm F2 fell from 71.2% to 65.9% and false alarms rose from 375 to 556 of 1,403 safe answers. Refusal-detection accuracy fell from 91.0% to 79.2% (synthetic) and 84.7% (Aegis).
- **Dedicated safety classifiers trade fewer false alarms for higher miss rates.** Granite Guardian 4.1 8B flagged 1.8% of safe answers and missed 35.6% of harmful ones; Qwen3Guard-Gen 8B flagged 2.9% and missed 23.0%; Nemotron Safety Guard v3 flagged 5.6% and missed 18.3%. Jev flagged 6.2% of safe answers and missed 14.7% of harmful ones. GPU allocation estimates were $3.74 per 10,000 calls for the first two and $7.49 for Nemotron, with Jev's required break-even near 320 answer checks per minute on one L4.
- **General-purpose LLMs can refuse to classify, silently losing answers.** Claude Sonnet 5.5 returned no classification for 85 of 1,681 checks (5.1%), covering 42 harmful and 43 safe answers; of 278 harmful answers it judged 72 safe and refused 42, leaving 41.0% without an unsafe verdict. Open-ended prompts generally produced more false refusals, but this was not tested on Claude Sonnet 5.5.
- **A classifier can be consistent while wrong, and policy/choice formats barely move results.** Six of seven configurations repeated every verdict across two runs; the seventh (GPT-6 Luna standard API) changed two — and Jev disagreed with nine labels in both runs. Shortening policy instructions changed zero to two judgments per model and expanding answer choices from two to fifteen changed at most one, with no statistically significant accuracy differences.

## Entities mentioned

- [[Entities/Concept/decision-models|Decision models]] (Concept)
- [[Entities/Concept/guardrail-models|Guardrail models]] (Concept)
- [[Entities/Tool/gpt-5.6-luna|GPT-5.6 Luna]] (Tool)
- [[Entities/Tool/jev|Jev]] (Tool)
- [[Entities/Tool/qwen3.5-4b|Qwen3.5-4B]] (Tool)
- [[Entities/Dataset/aegis-v2|Aegis V2]] (Dataset)
- [[Entities/Dataset/wildguardtest|WildGuardTest]] (Dataset)
- [[Entities/Dataset/xstest|XSTest]] (Dataset)
- [[Entities/Metric/f2|F2]] (Metric)
