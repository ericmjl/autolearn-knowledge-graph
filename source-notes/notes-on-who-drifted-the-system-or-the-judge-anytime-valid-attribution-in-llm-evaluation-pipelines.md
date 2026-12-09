---
type: "source-note"
title: "Notes on: Who Drifted: the System or the Judge? Anytime-Valid Attribution in LLM Evaluation Pipelines"
raw: "who-drifted-the-system-or-the-judge-anytime-valid-attribution-in-llm-evaluation-pipelines"
url: "https://arxiv.org/html/2606.15474"
created_at: "2026-12-09T20:03:40Z"
updated_at: "2026-12-09T20:03:40Z"
---

# Notes on: Who Drifted: the System or the Judge? Anytime-Valid Attribution in LLM Evaluation Pipelines

- Source: [[who-drifted-the-system-or-the-judge-anytime-valid-attribution-in-llm-evaluation-pipelines]]
- Link: <https://arxiv.org/html/2606.15474>

## What it says

A monitoring construction for LLM evaluation pipelines that separates a real system regression from a quiet change to the judge itself. A cheap judge scores every item, a strong judge is sampled under a budget, and one e-process watches the per-(rubric x stratum) cells for system drift. A fixed, human-labeled anchor set, held out before monitoring begins and re-scored by the current strong judge at a steady interleave, drives a second e-process on the judge-versus-human gap; a guard-window rule combines the two stopping times into a verdict of none, system, or judge. Because the anchors are frozen, only a judge change can move them, so the anchor process is a one-way mirror for judge drift. The design law is that the anchors must be provisioned to out-run the main process they guard, and the whole monitor runs at about 0.64 of the cost of strong-judging every item.

## Claims drawn from this source

- **A frozen human-labeled anchor set re-scored at a steady interleave is a one-way mirror for judge drift.** Anchors are drawn before monitoring starts and excluded from all main-process calibration; at every position i congruent to 0 mod rho, one anchor is re-scored by the current judge and the rescaled gap to its frozen human label feeds a second e-process. Improve the system or wreck it, the gap on the fixed anchors does not move; only a change in the judge can.
- **A guard-window rule turns two stopping times into an explicit none/system/judge verdict.** The verdict reads the first alarm positions of the main and anchor families; when both fire within guard width W, the verdict is judge by design, because a contaminated reference invalidates the main alarm. Widening W delays system attribution but cannot manufacture false judge verdicts beyond alpha_judge.
- **The anchor process must out-run the main process it guards.** Proposition 3 predicts misattribution monotonically non-increasing in W, the anchor interleave rate 1/rho, and anchor set size k, and non-decreasing in main sampling power. At the featured k=200 anchors and rate 1/5 with W=300, judge drift is detected with 0 judge-to-system misattribution; under-provisioned anchors (k=50, rate 1/20) let genuine judge drift land in system in 48-50 of 60 (HelpSteer2) and 54-58 of 60 (TL;DR) runs.
- **Naive repeated z-testing false-alarms on drift-free streams.** The de-facto practice of re-running a rolling window z-test at alpha=0.05 on the judge-versus-human gap false-alarms on 75% of drift-free streams, and 16 of 60 of its detections fire before the change point exists. A carefully calibrated Page-Hinkley detector holds its false-alarm budget but detects the real lenient bump only 8% of the time.
- **A real silent judge version bump is caught as judge drift.** A silent gemini-3.1-pro to 3.5-flash bump is detected as judge drift in 60/60 runs on HelpSteer2 with zero judge-to-system misattribution, and in 50/60 on TL;DR; the same bump leaves a +0.03 to +0.07 score signature in both domains. A strict-prompt policy change that genuinely contaminates the main monitor is correctly attributed on 110 of 120 contaminated runs at guard width W=300, and on 240/240 in the summarization domain where the shift is larger and the anchors fire faster.
- **The monitor runs at roughly half the cost of full strong-judging.** The featured configuration is at cost-fraction about 0.64 (HelpSteer2) / 0.63-0.65 (TL;DR) of strong-evaluating every item, versus 1.0 for full evaluation, from the 0.125 cheap floor plus the 0.30 main sampling rate and the 1/5 anchor interleave. A cheaper-but-deaf configuration (escalation pi_0=0.02 with rate-20 anchors) costs 0.21 but misses most system regressions.
- **Anchor refresh is needed when the human labels themselves become stale.** The construction assumes the human labels remain a valid reference; if the anchor items' true quality standard drifts conceptually, the anchor process keeps reporting judge-vs-anchor disagreement, but its reading as judge drift weakens until a periodic anchor refresh re-establishes the baseline.
