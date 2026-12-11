---
type: "evergreen"
title: "Cross-vendor agreement and binary facts attribute judge change from dataset change"
created_at: "2026-12-11T03:08:53Z"
updated_at: "2026-12-11T03:08:53Z"
inputs: ["notes-on-llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey", "a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic", "uncalibrated-judges-may-comment-but-must-never-block-the-merge"]
provenance_urls: ["https://jdurey.github.io/guides/llm-judge-calibration-and-qc/", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://pnakhat.com/writing/llm-judge-calibration-ci.html"]
refutation_status: "untested"
answers_questions: ["How should a refreshed golden set attribute pass-mark changes to the judge versus the dataset before the gate reopens?"]
---

# Cross-vendor agreement and binary facts attribute judge change from dataset change

Agent synthesis

A refreshed golden set earns its gate only when the pass-rate delta splits cleanly into judge-side and dataset-side effects, and the only honest split is a re-run of a fixed human-labeled set under both sides. The mechanism comes from two instruments running together: the refresh cycle publishes a versioned dataset with source window and scorer versions, and the calibration gate re-checks a fixed 30-50 item set every time the rubric or judge changes. In [[notes-on-llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey|the calibration source]], the binary-fact rubric replaces 1-to-5 star scales, cross-vendor panels cut false passes from 5% to 0.0% on seeded bugs while re-asking one model only proves agreement with its own blindspots, and stop reasons are checked in Python before any grade is trusted, since 324 of 88,000 audited calls returned HTTP 200 with a length cutoff or an empty thinking block.

The two instruments answer different halves of the question. According to [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|the golden-refresh evergreen]], the refresh cycle re-labels candidates under the current rubric and re-runs a calibration subset, so the dataset-side change is isolated from the judge-side change by the frozen window and the published diff. According to [[notes-on-llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey|the calibration source]], the judge-side delta is isolated by re-running the same 50 items first after every rubric edit and tracking exact pass/fail match plus false-pass rate rather than the raw average. A gate that shows only the new dataset's number cannot tell a judge upgrade from a traffic shift; the side-by-side re-run makes the delta attributable, and a false-pass rate, not a mean score, is the honest headline.

According to [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|the sampled merge-gate evergreen]], the gate stays advisory until the judge passes calibration, so the refresh loop plugs into the same promotion rule: the refreshed dataset gates, the approval waits on [[notes-on-llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey|the calibration report]], and silent truncation checked in Python keeps the judge honest on the front edge. Realistic failure is the quiet one: the golden set goes stale, the gate passes, and customers still complain on Wednesday, the failure the calibration source names as the reason an uncalibrated judge is worse than no metric at all.

The operating rule is concrete: freeze the production window, re-label and publish the new dataset, re-run the same fixed items under the old judge and the new one, and compare the two deltas before the gate reopens. Feed at least one real production failure into the set every release, and keep a judge advisory when the split is unreadable.

## Where it comes from

- [[notes-on-llm-as-a-judge-calibration-stopping-self-bias-verdict-flips-silent-truncations-josh-durey|LLM-as-a-Judge Calibration: Stopping Self-Bias, Verdict Flips & Silent Truncations · Josh Durey]]

## What this builds on

- [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]]
- [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]]
