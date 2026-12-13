---
type: "evergreen"
title: "An averaged baseline gate keeps CI honest; humans read the flips"
created_at: "2026-12-13T11:16:23Z"
updated_at: "2026-12-13T11:16:23Z"
inputs: ["notes-on-llm-evaluation-quality-gates-in-ci-cd-a-practical-guide-qaskills-sh", "a-pass-mark-on-a-flaky-judge-hides-its-own-false-alarm-rate"]
provenance_urls: ["https://qaskills.sh/blog/llm-evaluation-ci-cd-quality-gates", "https://github.com/hemanth1999k/mistrial", "https://tianpan.co/blog/2026/05/17/llm-judge-versioned-dependency-eval-history", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When a judge's pass mark band is wide (0.41 to 0.50 on tricky cases), what should the CI gate do and who owns the human read of verdict-flipped cases?"]
---

# An averaged baseline gate keeps CI honest; humans read the flips

Agent synthesis

An averaged baseline gate keeps a flaky judge from flaking CI, and the verdict-flipped cases still need a person, not the mean. The numerical gate decides the build; the human reads the band the gate reports.

In [[notes-on-llm-evaluation-quality-gates-in-ci-cd-a-practical-guide-qaskills-sh|the CI-gate guide]], the gate averages the metric across three or more runs, five for high-stakes gates, and gates on the mean, because a single run reads 0.78 false-alarm or 0.90 false-confidence around a true 0.84. An absolute 0.80 floor stays green while a strong system drifts toward it, while a stored baseline with a 0.03 tolerance fails only on a real slide. The gate aggregates per metric across the dataset, never per case, and scopes a fast single-run suite of 40 to 80 cases to pull requests, with the heavy averaged suite reserved for merges to main and nightlies. The job gets marked as a required status check so a red result blocks the merge, and the baseline updates through review, never by CI, so a slow drift of within-tolerance builds cannot ratchet quality down one tolerable step at a time.

A gate-risk probe in [[a-pass-mark-on-a-flaky-judge-hides-its-own-false-alarm-rate|the flaky-judge note]] shows what a wide band looks like: a 0.5 pass mark under gpt-5.4-mini lands in a 0.41 to 0.50 band on 32 tricky cases and trips red 90% of the time with nothing changed, while gpt-5.4-nano trips red 100% of the time and gpt-5.5 red 0%. Self-agreement stays the primary gate: a five-vote majority lifts self-agreement from 92% to 99%, and adaptive re-asking reaches the same numbers with 177 fewer calls. A sentinel re-checks a frozen, human-labeled anchor set on a schedule, exiting 0 STABLE, 2 JUDGE_DRIFT, or 3 anchors-changed. The pass mark is a translation, not a consensus. A human reads it on the cases that change: across the nano to gpt-5.5 swap, six cases flip and the translated 0.5 mark becomes about 0.62, landing in front of a person rather than into the average.

The numerical gate comes from [[notes-on-llm-evaluation-quality-gates-in-ci-cd-a-practical-guide-qaskills-sh|the CI-gate guide]]; the human loop comes from [[a-pass-mark-on-a-flaky-judge-hides-its-own-false-alarm-rate|the flaky-judge note]]. Put side by side, the two make one rule sharper: the gate owns the build, a person owns the flips. Run the averaged gate on a reviewed baseline, report the false-alarm band next to the score, and route the verdict-flipped and low-agreement cases to a human. Trend the aggregate per metric over releases, because a per-build gate cannot see the slow drift of fifty small tolerable changes.

## Where it comes from

- [[notes-on-llm-evaluation-quality-gates-in-ci-cd-a-practical-guide-qaskills-sh|LLM Evaluation Quality Gates in CI/CD: A Practical Guide | QASkills.sh]]

## What this builds on

- [[a-pass-mark-on-a-flaky-judge-hides-its-own-false-alarm-rate|A pass mark on a flaky judge hides its own false-alarm rate]]
