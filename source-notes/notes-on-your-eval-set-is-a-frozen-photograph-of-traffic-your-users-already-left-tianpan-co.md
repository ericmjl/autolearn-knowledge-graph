---
type: "source-note"
title: "Notes on: Your Eval Set Is a Frozen Photograph of Traffic Your Users Already Left - TianPan.co"
raw: "your-eval-set-is-a-frozen-photograph-of-traffic-your-users-already-left-tianpan-co"
url: "https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph"
created_at: "2026-12-18T13:01:33Z"
updated_at: "2026-12-18T13:01:33Z"
---

# Notes on: Your Eval Set Is a Frozen Photograph of Traffic Your Users Already Left - TianPan.co

- Source: [[your-eval-set-is-a-frozen-photograph-of-traffic-your-users-already-left-tianpan-co]]
- Link: <https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph>

## What it says

An eval set measures quality on a specific distribution of inputs, not on quality itself. Production traffic drifts in the ways users discover new use cases, abandon old patterns, and probe edges adversarially. A frozen suite then scores a stale distribution, and the survivorship trap (labelable queries are solved problems) compounds the drift. The fix is a living eval: sampled fresh from production on a recurring cadence, stratified rather than shuffled, with examples retired as aggressively as they are added, a frozen regression core kept as an anchor, and scores sliced by cohort and recency instead of reported as a single aggregate.

## Claims drawn from this source

- **An eval set measures quality on a specific input distribution, not quality itself.** Quote a benchmark number without quoting the distribution it was computed over is like reporting a temperature without saying where the thermometer was.
- **Production traffic drifts in three ways.** Users discover new use cases, abandon old patterns (a query type can fall from 30% of the eval to 4% of live traffic), and probe edges adversarially.
- **A benchmark gain measures progress on a distribution users have left.** The most dangerous version is silent: no alarm, no failed CI check, just a green checkmark that is the thing leadership looks at.
- **Survivorship trap skews eval sets toward solved problems.** Queries that are easy to label are disproportionately ones the current model already handles well, so the eval cannot see the messy, novel inputs that crash the model.
- **Survivorship bias plus distribution drift compounds.** One says you are testing the wrong inputs; the other says even within the right inputs you over-weight the easy ones; together they produce an eval that is enthusiastically, confidently wrong.
- **Refresh the eval as a living artifact.** Sample live production traffic on a recurring cadence (weekly or biweekly), roughly 1-5% per endpoint, stratified by use case so rare-but-important paths are weighted up; retire examples as aggressively as you add them; keep a frozen regression core; and budget real labeling work.
- **Slice the score, never report only the aggregate.** Break the eval by query cohort (billing, diagnostics, how-to, open-ended chat) and by recency (score the newest cohort vs the oldest); a 94% score on year-old examples vs 73% on last month's examples quantifies the drift directly.
- **An un-refreshed eval is a decaying hypothesis, not ground truth.** Every day after the day it was written, the hypothesis that the set resembles what users send is a little less true; the org then makes release and roadmap decisions on a number computed over traffic users left months ago.
