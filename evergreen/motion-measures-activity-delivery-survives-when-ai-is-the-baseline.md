---
type: "evergreen"
title: "Motion measures activity; delivery survives when AI is the baseline"
created_at: "2026-12-30T03:06:10Z"
updated_at: "2026-12-30T03:06:10Z"
inputs: ["notes-on-measuring-ai-productivity-why-your-numbers-are-flat-and-your-rework-is-up-unblocked", "pr-outcomes-replace-stopwatch-timing-once-ai-is-the-baseline"]
provenance_urls: ["https://getunblocked.com/blog/measuring-ai-productivity/", "https://deniz.in/metr-s-follow-up-to-its-ai-coding-slowdown-study-faltered-when-developers-refuse", "https://pipelinemag.ai/posts/metr-broken-control-group-ai-coding-dependency/", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["When AI is the baseline, what outcome metrics survive beyond merged/dropped/reverted PRs — e.g. review-time, rework rate, or flake rates — and do they hold up under version and model drift?"]
---

# Motion measures activity; delivery survives when AI is the baseline

Agent synthesis

Motion measures activity, and delivery is what survives when AI is the baseline. In [[notes-on-measuring-ai-productivity-why-your-numbers-are-flat-and-your-rework-is-up-unblocked|the new source]], a DX study of 400 organizations found AI usage up about 65% while PR throughput rose only 7.76%, and CircleCI found median teams pushing 15% more throughput to feature branches while main-branch throughput dropped 7%, with main-branch merge success at 70.8%, the lowest in over five years.

The four baseline metrics are cycle time as a median, review time paired with the share of PRs merging with no review, rework within 30 days of merge, and defect escape rate. Faros found review time up 91% in high-adoption teams and 31.3% more PRs merging with no review. The author's monorepo deleted 836 commits worth 215,653 lines, with 27% under 30 days old (20.8% at a 14-day threshold). Defect escape cannot be reconstructed after the fact: once AI is embedded in the workflow, the pre-AI signal is gone, so the habit starts while the baseline still exists.

Outcome counts at the review gate do not survive a review queue that backs up until reviewers stop reviewing. Cycle time and rework must be read together, because throughput up with rework flat is a real gain while throughput up with rework climbing is reshipping the same work twice. Baseline per engineer against their own pre-AI history, aggregate at team level, never per person, and watch cycle time, review time, young deletions, and escaped bugs before trusting any AI-productivity dashboard (see: [[pr-outcomes-replace-stopwatch-timing-once-ai-is-the-baseline|PR outcomes replace stopwatch timing once AI is the baseline]]).

## Where it comes from

- [[notes-on-measuring-ai-productivity-why-your-numbers-are-flat-and-your-rework-is-up-unblocked|Measuring AI productivity: Why your numbers are flat and your rework is up | Unblocked]]

## What this builds on

- [[pr-outcomes-replace-stopwatch-timing-once-ai-is-the-baseline|PR outcomes replace stopwatch timing once AI is the baseline]]
