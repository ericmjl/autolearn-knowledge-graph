---
type: "evergreen"
title: "Faithfulness judges inflate familiar outputs regardless of which model wrote them"
created_at: "2026-12-02T17:03:14Z"
updated_at: "2026-12-02T17:03:14Z"
inputs: ["notes-on-self-preference-bias-in-llm-as-a-judge", "judge-selection-needs-discriminability-and-low-self-preference-not-reputation", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://arxiv.org/abs/2410.21819", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How robust are claim-level faithfulness judges when the judge shares a model family with the generator, and does that degrade calibration?"]
links: [{"to": "judge-selection-needs-discriminability-and-low-self-preference-not-reputation", "rel": "extends", "why": "Note A builds on Note B’s discriminability/self-preference screening by adding the perplexity/familiarity mechanism and a familiarity probe."}, {"to": "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context", "rel": "extends", "why": "Note A builds on Note B by adding the perplexity/familiarity mechanism and a familiarity probe to the claim-level faithfulness check."}]
created: "2026-12-02T17:03:14Z"
date: "2026-12-02"
---
Agent synthesis

Faithfulness judges inflate familiar outputs regardless of which model wrote them. A claim-level faithfulness judge scores a grounded answer against its retrieved context, yet its scores shift with output familiarity: LLMs assign significantly higher evaluations to outputs with lower perplexity than human evaluators, regardless of whether the outputs were self-generated. Familiarity, not identity, is the mechanism. A judge of the generator's own family is therefore the worst case, but a different-family judge is not a cure either, because a stylistically similar output from the same agent, the same prompt template, or the same domain is equally familiar territory.

The judge-selection note already requires screening for discriminability first, then self-preference, and treats same-family judges as the most hazardous type. The new evidence sharpens the mechanism: the favoritism is a perplexity effect. 8 of 20 models showed positive self-preference in the earlier framework, and the new source adds that this is not a brand-recognition quirk but a familiarity gradient that humans do not exhibit. A faithfulness judge calibrated on its own generator's outputs learns the generator's style, length, and phrasing as the reference point; a lower-perplexity answer from that reference family scores higher on every axis, so the supported-claim ratio and the unsupported-claim localization both drift toward the generator's habits.

The practical fix is to combine the two guardrails. Keep the judge out of the generator's family and temperature 0, demand structured claim output, and calibrate against 20-50 human-labeled answers. Then add a familiarity probe: a set of held-out answers from other tools, styles, or domains that the faithfulness judge must grade fairly, confirming that its verdict does not swing with perplexity. The faithfulness note says the retrieved documents must survive past generation so claims can be verified; the new source shows that the score derived from them also carries the judge's own prior. Structured multi-dimensional forced-choice evaluation reduces self-preference bias by about 31.5% on average, and a perplexity-screened probe set extends that to the faithfulness gate. (see: claim-level faithfulness is the actionable check that a grounded model used its context) Treat a same-family judge as untrustworthy even when it clears discriminability, and block the gate on familiarity-gap regression just as on unsupported-claim rate.

## Where it comes from

- [[notes-on-self-preference-bias-in-llm-as-a-judge|Self-Preference Bias in LLM-as-a-Judge]]

## What this builds on

- [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]
- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]

## How it relates

- Extends [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]: Note A builds on Note B’s discriminability/self-preference screening by adding the perplexity/familiarity mechanism and a familiarity probe.
- Extends [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]: Note A builds on Note B by adding the perplexity/familiarity mechanism and a familiarity probe to the claim-level faithfulness check.

## Entities mentioned

- [[Entities/Concept/discriminability|Discriminability]] (Concept)
- [[Entities/Concept/faithfulness-judge|Faithfulness judge]] (Concept)
- [[Entities/Concept/familiarity-gap-regression|Familiarity-gap regression]] (Concept)
- [[Entities/Concept/same-family-judge|Same-family judge]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Method/familiarity-probe|Familiarity probe]] (Method)
- [[Entities/Method/structured-multi-dimensional-forced-choice-evaluation|Structured multi-dimensional forced-choice evaluation]] (Method)
- [[Entities/Metric/perplexity|Perplexity]] (Metric)
- [[Entities/Metric/supported-claim-ratio|Supported-claim ratio]] (Metric)
- [[Entities/Metric/unsupported-claim-localization|Unsupported-claim localization]] (Metric)
- [[Entities/Metric/unsupported-claim-rate|Unsupported-claim rate]] (Metric)
