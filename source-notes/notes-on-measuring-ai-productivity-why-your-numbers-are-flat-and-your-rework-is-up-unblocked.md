---
type: "source-note"
title: "Notes on: Measuring AI productivity: Why your numbers are flat and your rework is up | Unblocked"
raw: "measuring-ai-productivity-why-your-numbers-are-flat-and-your-rework-is-up-unblocked"
url: "https://getunblocked.com/blog/measuring-ai-productivity/"
created_at: "2026-12-30T03:01:35Z"
updated_at: "2026-12-30T03:01:35Z"
---

# Notes on: Measuring AI productivity: Why your numbers are flat and your rework is up | Unblocked

- Source: [[measuring-ai-productivity-why-your-numbers-are-flat-and-your-rework-is-up-unblocked]]
- Link: <https://getunblocked.com/blog/measuring-ai-productivity/>

## What it says

Brandon Waselnuk's Unblocked essay argues that AI usage up ~65% while PR throughput rose only 7.76% reveals a motion-versus-delivery gap: dashboards counting PR opens cannot distinguish shipping from thrash. Drawing on DX (400-organization study), METR (349-worker survey and the February 2026 57-developer follow-up), Faros (91% review-time rise, 31.3% of PRs merged with no review), and CircleCI (15% more feature-branch throughput while main-branch dropped 7%, 70.8% main merge success), the author proposes four baseline metrics: cycle time (median, not mean), review time, rework within 30 days of merge, and defect escape rate, aggregated at team level across AI-assisted versus non-AI work, never per engineer. The final move is a baseline built from the engineer's own pre-AI history, because borrowed conclusions do not transfer between companies.

## Claims drawn from this source

- **AI usage rose ~65% while PR throughput rose only 7.76%.** The DX 400-organization study, late 2024 through early 2026, found PR throughput up just 7.76% while AI usage rose roughly 65%.
- **Perception diverges from experience.** METR's May survey of 349 technical workers (87 software engineers) reported a median 3x faster and 2x more valuable work, while METR staff gave the lowest subgroup estimates; the 2025 trial, 16 developers on 246 tasks, showed 19% longer per-task time despite 24% predicted speedup and 20% post-hoc belief in speedup.
- **Review time is up 91% in high-AI-adoption teams.** Faros measured that review time was up 91% in teams with high AI adoption, so throughput charts counting when the PR opens are misleading.
- **31.3% more PRs merged with no review at all.** A separate Faros report found that 31.3% more PRs are merged with no review at all, meaning reviewers stop reviewing when the queue backs up.
- **Feature-branch motion grows while main-branch delivery drops.** CircleCI found the median team pushed 15% more throughput to feature branches while main-branch throughput dropped 7%; even the top 10% of teams with feature-branch throughput up ~50% saw main-branch activity stay roughly flat, and main-branch merge success sits at 70.8%, the lowest in over 5 years.
- **The four baseline metrics are cycle time, review time, 30-day rework, defect escape.** For each engineer, track cycle time (median, not mean), review time, rework within 30 days of merge, and defect escape rate, segmented at the team level between AI-assisted and non-AI work; the author runs rework as young deletions divided by all deletions (836 commits, 215,653 deleted lines, 27% rework, 20.8% at a 14-day threshold).
- **Baseline is only meaningful against the engineer's own history.** Same-engineer baselining kills confounds like tenure, seasonality, and self-selection; in DX's financial services case AI users increased PR throughput 30% over their own baseline while non-AI users increased 5% at the same company.
- **Flat throughput plus rising rework signals upstream misunderstanding, not measurement failure.** The gains disappear between the feature branch and main because the agent never actually understood the system; thrash is thrash, and the dashboard cannot answer what the agent actually knows about your system.
