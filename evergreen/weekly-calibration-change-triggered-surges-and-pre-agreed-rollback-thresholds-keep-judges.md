---
type: "evergreen"
title: "Weekly calibration, change-triggered surges, and pre-agreed rollback thresholds keep judges honest"
created_at: "2026-12-27T06:10:05Z"
updated_at: "2026-12-27T06:10:05Z"
inputs: ["notes-on-ai-evaluation-in-production-evals-as-regression-tests-pavel-glukhikh", "always-on-judges-age-through-drift-coverage-alignment-and-freshness"]
provenance_urls: ["https://iampavel.com/ai/evaluating-ai-systems-in-production/", "https://scorable.ai/post/ai-agent-monitoring-for-heads-of-ai", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should re-calibration fire for always-on judges: a 30-day calendar, or on detected drift from any of the four channels (score, failure-mode, alignment, coverage)?"]
---

# Weekly calibration, change-triggered surges, and pre-agreed rollback thresholds keep judges honest

Agent synthesis

Weekly calibration, change-triggered surges, and pre-agreed rollback thresholds keep judges honest where a single calendar cadence cannot. According to [[notes-on-ai-evaluation-in-production-evals-as-regression-tests-pavel-glukhikh|the production-eval source]], human review has three roles: a fixed weekly random sample, double-graded against the judge with agreement tracked; adjudication of every flagged case, judge-failed, user-reported, or gate-overridden; and a surge sample after any model, prompt, or index change, tapering as confidence returns. Judges stay measurable only if their model version is pinned and their answer position is randomized.

The two triggers interlock. The weekly sample catches slow drift that no event marks; the surge catches the discrete change a calendar would miss; and a trend over production samples, sliced by intent and corpus, plus human-override, regeneration, and escalation rates give the early warning at zero cost. Freshness is the second number that catches the move, with critical evaluators re-measured within 30 days and the rest within 90 (see: [[always-on-judges-age-through-drift-coverage-alignment-and-freshness|judges age through coverage, alignment, and freshness]]).

Pre-agreed thresholds close the loop. At what eval score, override rate, or complaint volume the build rolls back gets written down while calm, wired into the same paging as any production incident, and followed by a postmortem whose action items always include new golden-set cases. The golden set, 50 to 500 representative cases refreshed quarterly from production sampling, stays the executable specification both loops feed, and the calibration log showing judge-human agreement over time makes the whole program a byproduct of engineering that was needed anyway.

Run the weekly calibration and the change-triggered surge together, watch drift trends and override rates as one pipeline, and stop trusting a judge whose binary-criterion agreement has fallen below 80%.

## Where it comes from

- [[notes-on-ai-evaluation-in-production-evals-as-regression-tests-pavel-glukhikh|AI evaluation in production: evals as regression tests | Pavel Glukhikh]]

## What this builds on

- [[always-on-judges-age-through-drift-coverage-alignment-and-freshness|Always-on judges age through drift: coverage, alignment, and freshness]]
