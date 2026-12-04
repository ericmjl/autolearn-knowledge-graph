---
type: "evergreen"
title: "Ground-truth-free control tasks expose judge bias that blind evaluation hides"
created_at: "2026-12-04T09:02:25Z"
updated_at: "2026-12-04T09:02:25Z"
inputs: ["notes-on-llm-judge-bias-and-reliability-learnixo", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://learnixo.io/blog/eval-judge-bias", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do production LLM judge pipelines mitigate self/other-label bias when blind evaluation hides it, and what ground-truth-free control tasks can expose it?"]
links: [{"to": "self-and-other-labels-not-output-quality-drive-llm-judge-bias", "rel": "extends", "why": "Note A builds on Note B's label-driven bias claim by adding a concrete battery of ground-truth-free control tasks to expose and correct it."}]
created: "2026-12-04T09:02:25Z"
date: "2026-12-04"
---
Agent synthesis

Judge bias is invisible when you only score real outputs against real criteria; the only reliable detection comes from control tasks built so the correct verdict is known by construction. The new source's self-comparison tie test is the pattern: place the same response in both positions of a pairwise comparison and demand a tie; a consistent judge answers tie in both orderings, so a non-tie result exposes position bias, which sits at 65-75% of verdicts for GPT-4 at equal quality. The same logic covers verbosity (pair the gold-answer response with a deliberately padded twin; the wrong winner reveals length preference), self-enhancement (a different model family judges the cross-family output), calibration (rerun the same judgment 2-3 times; standard deviation above 0.5 on a 1-5 scale flags unreliable inputs), and sycophancy (a prompt where the agreeable response is wrong and the correct winner is the contradictory one). Together, they are the control tasks that blind evaluation cannot see. Blind scoring scores the outputs, which conflate authorship, style, and quality; control tasks hold authorship and quality constant and let the judge show itself, turning an invisible bias into a number you can act on. The self-and-other-labels note shows the failure moving past the model identity: the authorship label alone moves scores even with identical outputs, and the bias vanishes under blind evaluation. The Learnixo source shows the mirror: with quality held fixed, bias re-emerges and must be chased with control tasks. Watching both notes together, the fix is complementary, not exclusive: keep the Q&A and judge calls separate, and wrap every judge in a battery of self-constructed control tasks before trusting its verdicts on real data. Ask the judge to tie identical responses, beat a padded twin, re-run the same scoring, and watch it flinch when it should not.

## Where it comes from

- [[notes-on-llm-judge-bias-and-reliability-learnixo|LLM Judge Bias and Reliability | Learnixo]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]

## How it relates

- Extends [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]: Note A builds on Note B's label-driven bias claim by adding a concrete battery of ground-truth-free control tasks to expose and correct it.

## Entities mentioned

- [[Entities/Concept/blind-evaluation|Blind evaluation]] (Concept)
- [[Entities/Concept/blind-scoring|Blind scoring]] (Concept)
- [[Entities/Concept/calibration|calibration]] (Concept)
- [[Entities/Concept/control-tasks|Control tasks]] (Concept)
- [[Entities/Concept/judge-bias|Judge bias]] (Concept)
- [[Entities/Concept/position-bias|Position bias]] (Concept)
- [[Entities/Concept/self-enhancement|Self-enhancement]] (Concept)
- [[Entities/Concept/sycophancy|Sycophancy]] (Concept)
- [[Entities/Concept/verbosity|Verbosity]] (Concept)
- [[Entities/Method/self-comparison-tie-test|Self-comparison tie test]] (Method)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Metric/standard-deviation|Standard deviation]] (Metric)
