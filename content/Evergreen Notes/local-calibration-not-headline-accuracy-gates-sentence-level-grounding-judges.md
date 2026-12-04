---
type: "evergreen"
title: "Local calibration, not headline accuracy, gates sentence-level grounding judges"
created_at: "2026-12-04T04:02:35Z"
updated_at: "2026-12-04T04:02:35Z"
inputs: ["notes-on-llm-judge-groundedness-evaluation-calibration-protocol", "sentence-level-judgments-detect-when-grounded-agents-misread-context"]
provenance_urls: ["https://reliablecontext.com/articles/llm-judge-groundedness-calibration-protocol", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does a sentence-level grounding judge calibrate its threshold across domains?"]
links: [{"to": "sentence-level-judgments-detect-when-grounded-agents-misread-context", "rel": "extends", "why": "Note A builds on Note B's sentence-level detection approach by adding a local calibration gate and release conditions."}]
created: "2026-12-04T04:02:35Z"
date: "2026-12-04"
---
Agent synthesis

Approved local calibration, not headline accuracy, is what lets a sentence-level grounding judge gate a release. The detection layer answers whether an answer sentence is supported; calibration answers whether the judge can be trusted with that answer. The gap between the two is where sentence-level judges fail silently.

The mechanism is the calibration loop from the groundedness protocol: build the local reference set from the organization's own answers and costly errors, keep four operating labels (supported, contradicted, insufficient, answerable-but-abstained), add one controlled answer-causal contradiction per record while retaining the original evidence, blind two labelers, freeze and hash every input, and cross every candidate judge with every frozen answer. Comparisons must be paired by answer, with uncertainty clustered by source case. A release gate then demands per-class precision, recall, and specificity, confidence intervals, a reliability diagram for any confidence score, and a coverage-versus-human-review curve that sends low-confidence or out-of-scope cases to people. A judge that cannot meet the locally chosen bounds is unsuitable as a gate, and recalibration is required after material judge, generator, population, label-policy, or observed-drift changes.

According to the sentence-level grounding note, the detector is a token-similarity filter feeding a separate LLM judge, with the BERT stochastic checker for recall; the gate comes from the new source. The sampled note's point that a grounding system must check its own answers still holds, but it understates the precondition: the judge evaluating the sentences needs to be measured in turn. A 0.75-accuracy LLM detector is an instrument only after it clears Wilson intervals, a reliability diagram, and a holdout threshold fixed before the final run.

Start with the simplest gate: four-label local set, crossed judge runs, per-class bounds, confidence calibration, and a human-review path for the uncertain. Recalibrate on a frozen replay schedule so drift is caught even without a declared change. (see: sentence-level grounding judgments detect when grounded agents misread context)

## Where it comes from

- [[notes-on-llm-judge-groundedness-evaluation-calibration-protocol|LLM Judge Groundedness Evaluation Calibration Protocol]]

## What this builds on

- [[sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]]

## How it relates

- Extends [[sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]]: Note A builds on Note B's sentence-level detection approach by adding a local calibration gate and release conditions.

## Entities mentioned

- [[Entities/Concept/headline-accuracy|headline accuracy]] (Concept)
- [[Entities/Concept/local-calibration|local calibration]] (Concept)
- [[Entities/Concept/sentence-level-grounding-judge|sentence-level grounding judge]] (Concept)
- [[Entities/Method/calibration-loop|calibration loop]] (Method)
- [[Entities/Method/groundedness-protocol|groundedness protocol]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/wilson-interval|Wilson interval]] (Method)
- [[Entities/Tool/llm-detector|LLM detector]] (Tool)
- [[Entities/Tool/token-similarity-filter|token-similarity filter]] (Tool)
