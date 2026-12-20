---
type: "source-note"
title: "Notes on: Rethinking Harness Evolution: Why Test-Time Scaling Still Beats Automatic Harness Design"
raw: "rethinking-harness-evolution-why-test-time-scaling-still-beats-automatic-harness-design"
url: "https://octagono.org/blog/rethinking-harness-evolution/"
created_at: "2026-12-20T09:03:33Z"
updated_at: "2026-12-20T09:03:33Z"
---

# Notes on: Rethinking Harness Evolution: Why Test-Time Scaling Still Beats Automatic Harness Design

- Source: [[rethinking-harness-evolution-why-test-time-scaling-still-beats-automatic-harness-design]]
- Link: <https://octagono.org/blog/rethinking-harness-evolution/>

## What it says

The Allen Institute for AI and the University of Washington re-evaluate automatic harness evolution under matched compute budgets and find that reported gains largely vanish against simple test-time scaling baselines. Harness evolution is itself a search procedure that evaluates candidate harnesses on the same tasks it is measured on, so reported performance conflates genuine harness improvement with the statistical benefit of repeated sampling. Across four methods (parallel sampling, sequential refinement, harness evolution, and a new harness scaling, which adapts the harness per instance) under a unified inference budget, harness evolution underperforms parallel sampling and nearly never generalizes to held-out tasks.

## Claims drawn from this source

- **Harness evolution is a search procedure whose reported gains conflate improvement with repeated sampling.** The authors identify harness evolution as a multi-armed bandit over harnesses: if the evolution loop tries K harness configurations and reports the best, it is essentially running a bandit that allocates the same compute to direct parallel sampling.
- **Without unit tests, harness evolution degrades performance below the direct-sampling baseline.** Direct sampling from the initial harness reaches 68.2% average across Claude Opus 4.6, GPT-5.4, and GPT-5.4 mini; parallel sampling (best of K=5) lifts this to 72.3%, sequential refinement reaches 69.3%, harness evolution drops to 67.4%, and per-instance harness scaling reaches 71.8%.
- **The degradation is sharpest on the strongest model.** On GPT-5.4, direct sampling scores 75.3% while harness evolution drops to 69.7%, because self-generated feedback introduces noise that compounds errors rather than correcting them.
- **With unit tests, harness evolution still trails parallel sampling.** Pass@1 with unit tests: parallel sampling reaches 86.0% average (84.8% on Claude Opus 4.6, 87.1% on GPT-5.4), harness evolution only 75.8% barely above the 72.9% baseline, and harness scaling 82.6%; on pass@5, sequential refinement leads at 91.8%, harness scaling 89.3%, parallel sampling 86.0%, and harness evolution 86.2%.
- **Evolved harnesses barely transfer to held-out tasks.** With 45 training tasks, 10 validation tasks, and 34 held-out test tasks, the evolved harness improves Claude Opus 4.6 by 1.2 points and GPT-5.4 by 0.0 points, an average 0.6-point gain over the initial harness versus 3-10 points reported within-distribution.
- **Evolved edits are rational and well-motivated, but their returns are bounded.** The meta agent adds prompt rules (produce deliverables early, copy fragile state before mutating), middleware enforcement (turn-budget trackers, oversized-output truncation, finalization gates), and tool-guidance corrections, yet most changes encode information a competent agent can rediscover within a single rollout, saving time on tasks it could already solve.
- **Terminal-Bench is not a harness-sensitive benchmark.** Agents already reach 69.9% on Claude Opus 4.6 and 75.3% on GPT-5.4 under direct sampling, leaving failures that are model-level limitations, not harness deficiencies; a minimal shell tool plus a basic prompt suffices for most solvable tasks.
- **Harness evolution should be evaluated on benchmarks that leave substantial headroom and depend heavily on harness design.** The authors argue for benchmarks with tough tasks and strong harness dependence (specialized tools, complex workflows, custom skills), where a better harness can expand the set of solvable problems rather than just save time.
