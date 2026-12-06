---
type: "evergreen"
title: "Self- and other-labels, not output quality, drive LLM judge bias"
created_at: "2026-11-28T14:02:00Z"
updated_at: "2026-11-28T14:02:00Z"
inputs: ["notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges", "sentence-level-judgments-detect-when-grounded-agents-misread-context"]
provenance_urls: ["https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does the sentence-level LLM judge fail when it shares the model, prompt, or context with the Q&A call it is judging?"]
links: [{"to": "sentence-level-judgments-detect-when-grounded-agents-misread-context", "rel": "extends", "why": "Note A builds on the sentence-level judging note by adding a new mechanism/condition: the judge’s own label can drive bias even when quality is held fixed, so independence alone is not full protection."}]
created: "2026-11-28T14:02:00Z"
date: "2026-11-28"
---
Agent synthesis

Self- and other-labels, not output quality, drive LLM judge bias: a judge inflates self-labeled selections and deflates other-labeled ones regardless of where the output actually came from. The mechanism comes from the authors' controlled design: ten LLMs judged narrative-constraint sets drawn from a shared pool, which carry no stylistic fingerprint, so any bias is authorship, not writing style. Under blind evaluation the bias disappears; under matched quality, the labels alone shift scores bidirectionally, even without naming any model, with only a small effect remaining in the opposite direction once selection quality and judge severity are controlled.

The sentence-level judgments note gives the deployment context: an independent judge scores each answer sentence, kept separate from the Q&A model so it cannot inherit the generation history, because grounding alone cannot tell you whether the agent read the context. The new evidence shows the failure moves past model identity: the judge's own label, not the text it scores, decides what it likes. A judge that inherits the Q&A call's framing, or is told it is judging its own output, scores that work higher even when the outputs are identical; the inflation and deflation happen without any model being named.

This means the independence constraint from the judging note is not full protection. The judge's label alone drives the bias, and that bias is invisible in blind evaluation and only appears once quality is held fixed, which is the same blind spot the sentence-level judge inherits when it is calibrated on real generated text, where style and authorship blend. (see: sentence-level judgments detect when grounded agents misread context) Keep the Q&A call and the judge call distinct, strip the authorship signal from the scoring prompt, and verify judge scores with a ground-truth-free control task where the bias cannot hide.

## Where it comes from

- [[notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges|Self- and Other-Labels Induce Bidirectional Bias in LLM Judges]]

## What this builds on

- [[sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]]

## How it relates

- Extends [[sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]]: Note A builds on the sentence-level judging note by adding a new mechanism/condition: the judge’s own label can drive bias even when quality is held fixed, so independence alone is not full protection.

## Referenced by

- Extended by [[capability-dependent-judge-leniency-calls-for-calibrated-multi-judge-ensembles|Capability-dependent judge leniency calls for calibrated multi-judge ensembles]]: A builds on B by adding the capability-leniency channel and calibrated ensemble remedy beyond B's label-driven bias account.
- Extended by [[ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]]: Note A builds on Note B's label-driven bias claim by adding a concrete battery of ground-truth-free control tasks to expose and correct it.
- Extended by [[statistical-calibration-corrects-error-rate-bias-but-not-authorship-bias|Statistical calibration corrects error-rate bias but not authorship bias]]: Note A builds on Note B's authorship-label mechanism and adds the orthogonal error-rate/calibration channel.

## Entities mentioned

- [[Entities/Concept/authorship-signal|authorship signal]] (Concept)
- [[Entities/Concept/blind-evaluation|Blind evaluation]] (Concept)
- [[Entities/Concept/judge-call|judge call]] (Concept)
- [[Entities/Concept/llm-judge-bias|llm judge bias]] (Concept)
- [[Entities/Concept/matched-quality|matched quality]] (Concept)
- [[Entities/Concept/output-quality|output quality]] (Concept)
- [[Entities/Concept/q-a-call|q&a call]] (Concept)
- [[Entities/Concept/scoring-prompt|scoring prompt]] (Concept)
- [[Entities/Concept/self--and-other-labels|self- and other-labels]] (Concept)
- [[Entities/Method/independent-judge|independent judge]] (Method)
- [[Entities/Method/sentence-level-judgments|sentence-level judgments]] (Method)
