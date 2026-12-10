---
type: "source-note"
title: "Notes on: Golden Eval Datasets Rot: How to Keep Yours Honest"
raw: "golden-eval-datasets-rot-how-to-keep-yours-honest"
url: "https://usqrd.com/insights/golden-eval-datasets-rot"
created_at: "2026-12-10T13:03:22Z"
updated_at: "2026-12-10T13:03:22Z"
---

# Notes on: Golden Eval Datasets Rot: How to Keep Yours Honest

- Source: [[golden-eval-datasets-rot-how-to-keep-yours-honest]]
- Link: <https://usqrd.com/insights/golden-eval-datasets-rot>

## What it says

The article argues that golden eval datasets rot silently within months as the world changes, the prompt evolves, and human labels drift as the implicit rubric shifts, and that the fix is versioning the set alongside prompts, partitioning the set into a stable regression core and a rolling fresh slice, and auditing old labels against the current rubric on a quarterly cadence so refresh never silently re-baselines the score history.

## Claims drawn from this source

- **Golden sets rot within months for three independent reasons.** The world changes, so cases assert answers that are now wrong. The prompt evolves past the examples it was scored against. Human labels drift as the implicit rubric shifts, and there is no error message for a label that was correct in March and wrong now.
- **Eval sets belong in the same repo as prompts, under the same review.** Every run should record the prompt/agent version, the eval-set version, and the scoring rubric version; a score without a dataset version attached is noise, not signal.
- **Refresh the set on a cadence that adds cases without rewriting history.** Triage new candidate cases weekly, version a refresh monthly into a rolling fresh slice, and audit a sample of old labels against the current rubric quarterly.
- **Partition the set into a stable regression core and a rolling fresh slice.** The core holds cases that should always pass and changes only deliberately; the rolling slice grows coverage with recent edge cases. A core change is treated like a schema migration: bump the version, document what changed, re-baseline, and show a marked discontinuity on the historical chart.
- **Synthetic data pads known categories but never defines what the agent must handle.** A model's idea of a realistic example is the median case, and the median case is never the user's problem. The defining examples come from production traffic or a closed beta with real humans and instrumented logging.
- **Every production incident becomes a golden case before it is closed.** Reproduce the failure, label the correct behaviour, add it to the set, and only then fix it, the same discipline as a regression test.
- **The failure mode is a frozen green dashboard nobody believes.** A team that froze a solid set keeps a green dashboard while users get worse, then engineers stop looking at it. Trust is rebuilt by re-sourcing cases, re-auditing labels, and deliberately catching a real regression with the refreshed set.
- **Start with a reality check against real complaints.** Pull 50 recent thumbs-downs and check how many the eval set would have caught.
