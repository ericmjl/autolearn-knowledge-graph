---
type: "evergreen"
title: "A decayed golden set must be re-baselined before any score can be compared"
created_at: "2026-12-20T16:13:13Z"
updated_at: "2026-12-20T16:13:13Z"
inputs: ["notes-on-the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co", "content-anchored-labels-keep-a-golden-set-true-across-re-chunks"]
provenance_urls: ["https://tianpan.co/blog/2026/04/20/golden-dataset-decay-eval-liability", "https://github.com/aton-of-data/retrieval-eval", "https://tianpan.co/blog/2026/05/07/rag-eval-invalidation-corpus-update-paradox", "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When a golden set decays across a re-chunk, does that mean the model's scores are invalid too, and how do you re-score?"]
---

# A decayed golden set must be re-baselined before any score can be compared

Agent synthesis

A decayed golden set answers the wrong question. A pass rate that climbs toward 90% while users complain says the eval has stopped measuring reality, not that the system has improved. According to [[notes-on-the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co|the decay source]], the erosion runs through prompt leakage, cherry-picked composition, and label schema ossification, and score ceiling creep is the earliest visible signal of the three.

Content-anchored labels from [[content-anchored-labels-keep-a-golden-set-true-across-re-chunks|the content-anchored note]] make the drift legible where [[notes-on-the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co|the decay source]] only names the failure: every VALID, RE_ANCHORABLE, MERGED, SPLIT, or ORPHANED label class is a distinct kind of staleness, and the drift gate exits non-zero before scoring, so a set that has decayed fails the run instead of producing a plausible score. According to [[notes-on-the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co|the decay source]], that same drift is caught by four lightweight processes: a core set of 200 to 400 examples tagged with a creation date and a 90-day expiry, a daily production sampling job that pulls 50 random queries and flags uncertain cases, a weekly embedding-divergence check against the prior week's production sample, and a monthly review session where two engineers work the review queue.

The fix is re-baselining, not more examples. According to [[notes-on-the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co|the decay source]], the structured response on a trigger includes sampling production data, checking coverage gaps, retiring stale examples, adding new ones, and re-running calibration, and the triggers are a prompt, model, or major retrieval-configuration change, a production failure rate rising 10 to 15% without a matching eval pass-rate move, an embedding divergence crossing a healthy-period threshold, or a shipped feature that opens a new query surface. A fixed holdout never touched for iteration, refreshed from the rotation pool on a scheduled cadence, keeps a stable comparator distinct from the set that moves.

The model's scores inherit the decay. A 87% pass rate from October measured a rubric and a distribution that no longer exist, so the score is not invalidated by the decay itself but by the re-baseline: nothing can be compared until the eval set is re-basedlined and re-scored against the current distribution. Tag every example with an expiry, date a healthy-period embedding divergence threshold, and read the 10 to 15% gap between production failure and eval pass rate as a hard stop before any score is treated as signal (see: [[content-anchored-labels-keep-a-golden-set-true-across-re-chunks|a frozen eval is only valid against the index it was written against]]).

## Where it comes from

- [[notes-on-the-golden-dataset-decay-problem-when-your-eval-set-becomes-a-liability-tianpan-co|The Golden Dataset Decay Problem: When Your Eval Set Becomes a Liability - TianPan.co]]

## What this builds on

- [[content-anchored-labels-keep-a-golden-set-true-across-re-chunks|Content-anchored labels keep a golden set true across re-chunks]]
