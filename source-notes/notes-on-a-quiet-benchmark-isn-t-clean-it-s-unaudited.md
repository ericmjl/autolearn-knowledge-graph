---
type: "source-note"
title: "Notes on: A quiet benchmark isn’t clean. It’s unaudited."
raw: "a-quiet-benchmark-isn-t-clean-it-s-unaudited"
url: "https://posttrain.dev/blog/benchmark-health"
created_at: "2026-12-21T00:03:02Z"
updated_at: "2026-12-21T00:03:02Z"
---

# Notes on: A quiet benchmark isn’t clean. It’s unaudited.

- Source: [[a-quiet-benchmark-isn-t-clean-it-s-unaudited]]
- Link: <https://posttrain.dev/blog/benchmark-health>

## What it says

A blog post by Jongwon Park on benchmark health: the quiet benchmark is the one nobody has stress-tested, and a noisy tracker is often just the one run hard enough. The post follows 1,874 defect threads (1,616 genuine on a full re-read) across 62 agentic benchmark repos, tracking them through found, fixing, fixed, and open-with-no-merged-PR buckets. It argues that healthy benchmarks need a loop of capture, triage, fix, and versioned fix, not an errata page, and that defects cluster after release without tapering, so a one-time audit cannot end the work.

## Claims drawn from this source

- **Benchmark health is the discovery-to-fix loop, not a defect count.** An empty issue tracker looks healthy and a hundred open defect threads look broken, and often it is the reverse; the quiet benchmark is the one nobody has stress-tested, while the noisy one is run hard enough to surface what is wrong.
- **Most reported defects do get fixed.** Of the 1,616 genuine defects, 817 were fixed (merged-PR evidence), 132 were fixing, 315 were open, and 352 were closed with no merged PR, so closed is not the same as fixed and health views must track merge evidence, not GitHub state.
- **Defects cluster after release and do not taper.** 882 defects (62%) surfaced in the first year, 547 (38%) after it, and roughly 137 in the last 90 days alone, so a one-time audit cannot be the end of it.
- **Re-auditing after a fix can drive failure rates back up.** BenchJack (Wang et al., 2026) shows that after one round of patches, re-auditing drives the hack rate back up, and a couple of benchmarks needed several iterations to fully close.
- **Agentic benchmarks carry far more defects per task than static ones.** Among the top 10 by GitHub stars in each class, agentic benchmarks average about 266 defects per 1,000 tasks and static ones 57, roughly 4.6x or about 7x at the median benchmark; agentic tasks give defects more places to live (setup, tools and APIs, environment, harness, verifier logic, trajectory).
- **Benchmarks are updated and re-scored, not just errata.** Terminal-Bench fixed 28 of its 89 tasks and the top agent jumped about 12 points while the ranking largely held, so a fix touching a handful of tasks can change the headline number; re-scoring only the fixed tasks per model keeps the score on the current version without a full re-run.
- **Raw defect counts are not a health score.** A real health metric normalizes by task count and adoption (stars, clones, runs), because an unaudited benchmark looks clean only because nobody has hit its defects yet.
