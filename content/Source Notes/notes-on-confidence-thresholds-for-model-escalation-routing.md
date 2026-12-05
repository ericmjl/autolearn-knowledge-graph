---
type: "source-note"
title: "Notes on: Confidence Thresholds for Model Escalation Routing"
raw: "confidence-thresholds-for-model-escalation-routing"
url: "https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/"
created_at: "2026-12-04T03:01:46Z"
updated_at: "2026-12-04T03:01:46Z"
created: "2026-12-04T03:01:46Z"
date: "2026-12-04"
---
- Archived full text: [[confidence-thresholds-for-model-escalation-routing|Full archived text, with credits]]
- Link: <https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/>

## What it says

OpenRouter's guide on confidence-based escalation for model routing: a cheap model answers each request and reports a numeric self-confidence score, and the routing code sends requests below a threshold to a stronger model. The guide argues that the score is a ranking signal, not a calibrated probability, so thresholds must be set by measuring error rates per score band on a representative sample of own traffic rather than copied from any guide. It covers five steps: force the score with structured outputs, set the starting cutoff from the measured error-rate-by-band curve, tune against accuracy/cost/latency, route in code (same-function retry or separate first pass), and monitor the score distribution, escalation rate, and error rate on non-escalated answers in production.

## Claims drawn from this source

- **Self-reported confidence is usable as a ranking, not a calibrated probability.** The score is a self-report produced the same way as the answer, so it carries the same uncertainty; a 0.85 on one prompt is not interchangeable with a 0.85 on another. What can be measured is the ordering: if lower-scored answers are wrong more often, the ranking is usable for routing.
- **Force the confidence score with structured outputs, not free text.** Use a response_format of type json_schema requiring both an answer and a numeric confidence between 0 and 1, since nothing requires a model to hedge in prose. The 0-to-1 range goes in the field description, because Anthropic's structured outputs list minimum and maximum as unsupported.
- **The threshold comes from the error rate per score band on your own traffic.** Run a representative sample through the cheap model, record each score and whether the answer was correct, group by band, and set the cutoff where the error rate climbs. In the worked example (200 requests), the error rate jumps below 0.70, so 0.7 is the candidate cutoff; escalating the two bands under it (14% of requests) drops the error rate on kept answers from just under 10% to about 4%.
- **Start conservative and relax the threshold later.** Over-escalating costs money; under-escalating ships confident wrong answers. The guide recommends starting on the conservative side and relaxing once the re-tuning data accumulates.
- **The accuracy-cost-latency tradeoff has no free lunch.** Raising the cutoff sends more borderline answers for a second call: in the worked example, moving from 0.70 to 0.85 escalates 32% of requests and cuts the kept-answer error rate from about 4% to about 2%, while adding a second round trip that can hit a latency ceiling.
- **Strict-mode enforcement and structured output support vary by provider endpoint.** strict: true asks providers with native strict mode to enforce the schema exactly, but some treat the schema as a strong hint, so validate the parsed JSON. Support is per endpoint rather than per model, so filter models to those with at least one supporting endpoint and set require_parameters: true so unsupporting endpoints are not chosen.
- **Pick a routing pattern that records the data needed for re-tuning.** Either wrap the cheap call and same-function retry in one function so the policy lives in one place, or run a separate first pass that logs the cheap answer and score so the escalation rate and score-error alignment can be re-measured later. Fallbacks fire on errors, not on low confidence, so the two mechanisms are distinct but compose.
- **Log the score distribution, escalation rate, and error rate on non-escalated answers, and re-tune on every change.** A threshold that fits at launch stops fitting when models or traffic change; swapping the cheap model or escalation target changes the score distribution, and shifting traffic moves the error bands. Logs from day one are the data for the Step 2 recalibration, and nothing raises an error when the cutoff stops working.

## Entities mentioned

- [[Entities/Concept/calibrated-probability|calibrated probability]] (Concept)
- [[Entities/Concept/confidence-based-escalation|confidence-based escalation]] (Concept)
- [[Entities/Concept/routing-code|routing code]] (Concept)
- [[Entities/Concept/self-confidence-score|self-confidence score]] (Concept)
- [[Entities/Concept/self-reported-confidence|self-reported confidence]] (Concept)
- [[Entities/Concept/stronger-model|stronger model]] (Concept)
- [[Entities/Method/free-text|free text]] (Method)
- [[Entities/Method/structured-outputs|structured outputs]] (Method)
- [[Entities/Tool/openrouter|OpenRouter]] (Tool)
- [[Entities/Metric/error-rate|Error rate]] (Metric)
- [[Entities/Metric/escalation-rate|escalation rate]] (Metric)
