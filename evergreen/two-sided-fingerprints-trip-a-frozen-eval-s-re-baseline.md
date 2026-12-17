---
type: "evergreen"
title: "Two-sided fingerprints trip a frozen eval's re-baseline"
created_at: "2026-12-17T06:09:20Z"
updated_at: "2026-12-17T06:09:20Z"
inputs: ["notes-on-your-eval-set-is-rotting-a-theme-fingerprint-drift-check", "a-frozen-eval-is-only-valid-against-the-index-it-was-written-against"]
provenance_urls: ["https://dev.to/codepro_9661/your-eval-set-is-rotting-a-theme-fingerprint-drift-check-1d03", "https://tianpan.co/blog/2026/05/07/rag-eval-invalidation-corpus-update-paradox", "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does a frozen eval detect index drift between the eval tasks and the live index, and when should the fingerprint check trigger a re-baseline?"]
---

# Two-sided fingerprints trip a frozen eval's re-baseline

Agent synthesis

A frozen eval rots on two axes, so a two-sided fingerprint trips the re-baseline instead of a calendar date.

The substrate side comes from [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|the frozen-eval note]]: the index decides which document is authoritative for a query, and a v1-calibrated eval goes stale the moment the corpus moves. The fix there is a top-5 document ID fingerprint, re-run after every corpus update, with a regeneration flag when more than 30% of queries change their top-1 result. The task side comes from [[notes-on-your-eval-set-is-rotting-a-theme-fingerprint-drift-check|the theme-fingerprint source]]: production prompts drift while eval prompts stay frozen, so scores climb while real quality sinks, and a weekly Jaccard check against production logs trips a stale verdict below 0.6. The job writes one JSON line with a verdict column, and a stale verdict triggers a rebuild before any model comparison.

The synthesis the two inputs do not state alone: the two fingerprints measure different things at different levels. The index fingerprint watches the substrate that decides what is authoritative; the theme fingerprint watches the vocabulary of the tasks that the eval still asks. A green index fingerprint with a red theme fingerprint (and the reverse) is exactly the disagreement a single 30%-threshold check hides, and a model shopping call should never run on a rotting eval set even when the substrate looks fresh (see: [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|a frozen eval is only valid against the index it was written against]]). Treat whichever fingerprint goes stale as the trigger to stop the comparison and re-baseline, whether the drift came from the corpus or the tasks.

## Where it comes from

- [[notes-on-your-eval-set-is-rotting-a-theme-fingerprint-drift-check|Your Eval Set Is Rotting: A Theme-Fingerprint Drift Check]]

## What this builds on

- [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|A frozen eval is only valid against the index it was written against]]
