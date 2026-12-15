---
type: "evergreen"
title: "Cross-family ensembles turn inter-judge agreement into a quality signal"
created_at: "2026-12-15T14:09:40Z"
updated_at: "2026-12-15T14:09:40Z"
inputs: ["notes-on-the-llm-as-judge-ensemble-that-agreed-because-all-judges-were-the-same-family-tianpan-co", "blind-panels-hide-names-not-self-preference-bias"]
provenance_urls: ["https://tianpan.co/blog/2026-06-03-the-llm-judge-ensemble-that-agreed-because-all-judges-were-the-same-family", "https://www.startrise.io/blog/llm-judge-bias/", "https://mlflow.org/articles/integrating-evaluation-into-ai-workflows-2026-guide/", "https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What actually removes self-preference bias from blind judging panels beyond measuring and disclosing it?"]
---

# Cross-family ensembles turn inter-judge agreement into a quality signal

Agent synthesis

A cross-family judge ensemble makes inter-judge agreement a quality signal; a same-family ensemble measures intra-family consistency and reports it as inter-rater reliability. The mechanism is in the sampling: three rubric variants of one model share training corpora, post-training preferences, and stylistic priors, so they are not three samples of reasonable graders but three samples of one family judging under three prompts. Per [[notes-on-the-llm-as-judge-ensemble-that-agreed-because-all-judges-were-the-same-family-tianpan-co|the cross-family source]], self-preference adds roughly 10 to 25 percent uniform bias when judge and candidate match, and family bias survives even when the checkpoint differs but the lineage matches. The fix is sampling: one judge per family, the candidate's family kept in the minority, aggregation weighted by per-family calibration against a human gold set or strict all-three-agree with human review, position-swap orderings, and per-family bias reported as standing metadata. In [[blind-panels-hide-names-not-self-preference-bias|the blind-panel note]], 839 blind cross-judgings across ten judges ran self-bias from +7.04 to -1.39, and leniency must be subtracted before reading the number; blinding hides names, not familiarity. Measuring and disclosing the bias does not remove it. The ensemble measures quality only when the judges sample the population it is meant to represent, and a composition policy that forbids all-one-family ensembles is the cheapest rule that makes the number mean something. Budget roughly 3x a single judge for the anchor family and keep the gold set fresh.

## Where it comes from

- [[notes-on-the-llm-as-judge-ensemble-that-agreed-because-all-judges-were-the-same-family-tianpan-co|The LLM-as-Judge Ensemble That Agreed Because All Judges Were the Same Family - TianPan.co]]

## What this builds on

- [[blind-panels-hide-names-not-self-preference-bias|Blind panels hide names, not self-preference bias]]
