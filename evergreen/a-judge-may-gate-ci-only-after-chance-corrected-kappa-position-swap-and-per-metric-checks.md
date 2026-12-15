---
type: "evergreen"
title: "A judge may gate CI only after chance-corrected kappa, position-swap, and per-metric checks pass"
created_at: "2026-12-15T22:14:37Z"
updated_at: "2026-12-15T22:14:37Z"
inputs: ["notes-on-llm-as-judge-vs-human-evaluation-0-6-before-ci-gen-i", "fresh-human-labels-and-kappa-keep-a-calibrated-judge-honest"]
provenance_urls: ["https://genalphai.com/llm-as-judge-evaluation-close-the-human-review-gap/", "https://selfship.ai/blog/llm-as-a-judge/", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do teams calibrate deterministic and LLM judges against human review in production trajectory evaluation?"]
---

# A judge may gate CI only after chance-corrected kappa, position-swap, and per-metric checks pass

Agent synthesis

A judge may gate CI only after chance-corrected kappa, position-swap checks, and per-metric thresholds pass on a frozen calibration set, not after a raw pass rate looks green.

Judging runs about $0.003 per case against $25 to $150 for human review, so a fast, biased judge can turn every pull request into confidence theater. Exact-match agreement overstates Cohen's kappa by 33 to 41 percentage points on MT-Bench, so a headline like "about 80% human agreement" maps to kappa near 0.5. In [[notes-on-llm-as-judge-vs-human-evaluation-0-6-before-ci-gen-i|the calibration source]], the gate sequence freezes the rubric and score scale, collects 100 to 300 double-annotated labels, computes inter-annotator kappa before trusting the gold set, scores the same set with the judge (at least three replicates), dual-orders every pairwise case, and reports kappa next to the pass rate.

Per-metric thresholds replace the single blended quality score. In [[notes-on-llm-as-judge-vs-human-evaluation-0-6-before-ci-gen-i|the calibration source]], correctness, faithfulness, safety, latency, cost, valid JSON, and refusal policy each pass or fail on their own line, with an 85% pass-rate default, an 80 to 85% warning band, and above 90% treated as a stale or too-easy eval set. According to [[notes-on-llm-as-judge-vs-human-evaluation-0-6-before-ci-gen-i|the calibration source]], no judge is uniformly reliable: rankings shift up to about 14 positions across benchmarks, nine-judge panels collapse to roughly two independent votes, and a multilingual product can show 90% pairwise accuracy while a global threshold hides a 43-point acceptance-rate gap across 23 languages. According to [[fresh-human-labels-and-kappa-keep-a-calibrated-judge-honest|the fresh-labels note]], the audit holds the rubric versioned as a schema and swaps answer order. Per-metric gates, panel fragility, and the multilingual acceptance-rate gap become mandatory checks rather than advisory remarks.

Do not promote a judge to gate status until kappa and position-swap checks pass on the frozen calibration set; gate the metrics separately, and re-run the full protocol when the judge model, rubric, traffic distribution, or product surface changes.

## Where it comes from

- [[notes-on-llm-as-judge-vs-human-evaluation-0-6-before-ci-gen-i|LLM as Judge vs Human Evaluation: κ 0.6 Before CI — Genαi]]

## What this builds on

- [[fresh-human-labels-and-kappa-keep-a-calibrated-judge-honest|Fresh human labels and kappa keep a calibrated judge honest]]
