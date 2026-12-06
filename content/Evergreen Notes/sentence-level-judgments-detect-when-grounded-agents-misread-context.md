---
type: "evergreen"
title: "Sentence-level judgments detect when grounded agents misread context"
created_at: "2026-11-21T15:02:34Z"
updated_at: "2026-11-21T15:02:34Z"
inputs: ["notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services", "grounding-reduces-hallucination-but-cannot-eliminate-it"]
provenance_urls: ["https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How can you detect or measure when a grounded/RAG agent is misreading the retrieved context, rather than just trusting that retrieval happened?"]
links: [{"to": "grounding-reduces-hallucination-but-cannot-eliminate-it", "rel": "extends", "why": "Note A builds on Note B’s limit of grounding by adding a sentence-level detection layer and a recommendation for checking grounded answers."}]
created: "2026-11-21T15:02:34Z"
date: "2026-11-21"
---
Agent synthesis

Grounding alone cannot tell you whether an agent actually read the retrieved context, but sentence-level grounding judgments can. The mechanism is a measurement layer: the RAG pipeline stores the context, question, and answer for each query, then an independent judge scores each sentence in the answer from 0 (directly grounded in context) to 1 (no basis in context), with the judge kept separate from the Q&A model so it cannot inherit the generation history.

The four detection approaches and their trade-offs come from the new source note. The LLM prompt-based detector scored 0.75 accuracy and 0.94 precision at one LLM call; the BERT stochastic checker scored 0.76 accuracy and 0.90 recall at N+1 calls by regenerating the answer and flagging sentences that vary across generations; semantic similarity and token similarity detectors are cheap and precise but weak in recall (0.02 to 0.03). The recommendation is the combination: a token-similarity filter to drop the most evident hallucinations, then the LLM prompt-based detector to catch the harder ones, since the LLM detector's cost stays constant as context grows while semantic similarity costs grow with the number of sentences.

According to the sampled grounding note, RAG reduces hallucinations and retraining cost but cannot eliminate them, because models can misinterpret retrieved context, merge outdated and updated information, and fail to recognize missing information. The synthesis is that grounding and detection are not alternatives. Grounding lowers hallucination; the sentence-level judge measures whether the grounded answer survived the generation intact. A system that grounds and then never checks its own answers repeats the same mistake in the loop; a system that grounds, judges each sentence, and thresholds the score can detect misreads before they reach the user. The BERT stochastic checker fits the same loop as a recall-heavy oracle, catching the variation that the single-pass judge misses when the original generation happens to look plausible.

Start with a token-similarity filter in front of a separate LLM prompt-based judge, keep the judge's model, memory, and parameters independent of the Q&A call, and tune the threshold per domain. Use the BERT stochastic checker when recall matters more than latency, since it pays N+1 calls for 0.90 recall.

## Where it comes from

- [[notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Detect hallucinations for RAG-based systems | Amazon Web Services]]

## What this builds on

- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]

## How it relates

- Extends [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]: Note A builds on Note B’s limit of grounding by adding a sentence-level detection layer and a recommendation for checking grounded answers.

## Referenced by

- Extended by [[local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]]: Note A builds on Note B's sentence-level detection approach by adding a local calibration gate and release conditions.
- Extended by [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]: Note A builds on the sentence-level judging note by adding a new mechanism/condition: the judge’s own label can drive bias even when quality is held fixed, so independence alone is not full protection.
- Extended by [[token-level-detection-with-nli-explanation-beats-sentence-level-judging-at-production|Token-level detection with NLI explanation beats sentence-level judging at production volume]]: Note A builds on Note B's grounding-plus-detection loop and adds a token-level/NLI mechanism and production-volume framing.
- Extended by [[token-level-reference-deltas-localize-misreads-sentence-level-judges-only-flag|Token-level reference deltas localize misreads sentence-level judges only flag]]: Note A builds on Note B’s sentence-level misread detection by adding token-level localization of ungrounded spans.

## Entities mentioned

- [[Entities/Concept/hallucination|hallucination]] (Concept)
- [[Entities/Concept/rag|RAG]] (Concept)
- [[Entities/Concept/sentence-level-grounding-judge|sentence-level grounding judge]] (Concept)
- [[Entities/Method/bert-stochastic-checker|BERT stochastic checker]] (Method)
- [[Entities/Method/llm-prompt-based-detector|LLM prompt-based detector]] (Method)
- [[Entities/Method/semantic-similarity|semantic similarity]] (Method)
- [[Entities/Method/single-pass-judge|single-pass judge]] (Method)
- [[Entities/Tool/token-similarity-filter|token-similarity filter]] (Tool)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/precision|precision]] (Metric)
- [[Entities/Metric/recall|recall]] (Metric)
