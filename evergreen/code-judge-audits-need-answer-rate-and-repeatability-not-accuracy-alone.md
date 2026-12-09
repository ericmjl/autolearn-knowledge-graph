---
type: "evergreen"
title: "Code judge audits need answer rate and repeatability, not accuracy alone"
created_at: "2026-12-09T08:12:59Z"
updated_at: "2026-12-09T08:12:59Z"
inputs: ["notes-on-bias-in-the-loop-auditing-llm-as-a-judge-for-software-engineering", "judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument"]
provenance_urls: ["https://arxiv.org/html/2604.16790", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does the judge bias audit protocol look like for long-form generation tasks, where there is no A/B pair to length-control or swap?"]
links: [{"to": "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "rel": "supports", "why": "A independently shows that accuracy over answered items hides missing verdicts and hidden consistency failures, supporting B’s claim that judges need repeated validation rather than one-time calibration."}, {"to": "an-llm-judge-advises-while-deterministic-checks-decide", "rel": "supports", "why": "Both notes independently evidence that judge-only accuracy is insufficient and that deterministic/mechanical checks must gate or override the judge."}]
---

# Code judge audits need answer rate and repeatability, not accuracy alone

Agent synthesis

A code judge earns trust through answer-rate and repeatability checks, not accuracy alone. A generic Qwen judging model returns a structured verdict on only about 44% of CodeGen inputs, while a code-specialized Qwen returns one on about 99%, and accuracy computed over the answered items hides the missing verdicts entirely. The same repeatability gate surfaces a hidden anchoring failure: a judge with a 50.36 baseline consistency rate on TestGen posts a consistency rate of about 86 under a sentiment cue. The cue forces the same verdict over and over, not more reliable judging.

The gates that sit alongside the three presentation floors are answer rate (a well-formed structured verdict per item) and consistency rate (the same verdict across independent runs, reported per difficulty stratum). Twelve code-specific bias cues flip accuracy sign depending on which position holds the gold answer; a cue that lifts accuracy on gold-A pairs can collapse it on gold-B pairs. CodeRepair stays relatively stable, but TestGen spreads 25.36 to 88.12 across biases for a single judge, so consistency must be reported per stratum, and the hard end treated as the binding constraint.

The runtime gates from [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|the sampled judge-bias audit note]] are length-controlled pairs, position-swapped controls, and format-stripped comparisons, built to keep a score climb honest. What those floors cannot see comes from [[notes-on-bias-in-the-loop-auditing-llm-as-a-judge-for-software-engineering|the CodeJudgeBench audit]]: whether the judge emits a verdict at all, whether repeats agree, and how that agreement moves across difficulty. The audit that survives that gate is a five-floor protocol: presentation floors, the answer-rate floor, the repeatability floor with stratification, and escalation to compilation, tests, static analysis, or a human judge whenever repeated runs, positional swaps, or bias-versus-no-bias runs disagree.

A/B swap checks do not exist for long-form generation, and the controls do not transfer by default. Long-form code review and multi-candidate ranking sit outside the coverage of [[notes-on-bias-in-the-loop-auditing-llm-as-a-judge-for-software-engineering|the audit]], and for those regimes the protocol has to be re-derived pointwise: perturb the presentation while holding the evidence fixed, check repeat-run agreement, measure structured-verdict emission, and escalate on disagreement. A judge that cannot produce a verdict, or that commits to the same position under perturbation, has to be treated as unreliable, whatever its accuracy looks like on answered items.

## Where it comes from

- [[notes-on-bias-in-the-loop-auditing-llm-as-a-judge-for-software-engineering|Bias in the Loop: Auditing LLM-as-a-Judge for Software Engineering]]

## What this builds on

- [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|Judge bias audits convert a biased oracle into a calibrated instrument]]

## How it relates

- Supports [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]: A independently shows that accuracy over answered items hides missing verdicts and hidden consistency failures, supporting B’s claim that judges need repeated validation rather than one-time calibration.
- Supports [[an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]]: Both notes independently evidence that judge-only accuracy is insufficient and that deterministic/mechanical checks must gate or override the judge.
