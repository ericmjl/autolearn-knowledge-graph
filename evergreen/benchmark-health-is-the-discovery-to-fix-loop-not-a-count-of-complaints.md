---
type: "evergreen"
title: "Benchmark health is the discovery-to-fix loop, not a count of complaints"
created_at: "2026-12-21T00:10:31Z"
updated_at: "2026-12-21T00:10:31Z"
inputs: ["notes-on-a-quiet-benchmark-isn-t-clean-it-s-unaudited", "automated-benchmark-auditing-surfaces-major-defects-that-headline-scores-hide"]
provenance_urls: ["https://posttrain.dev/blog/benchmark-health", "https://arxiv.org/html/2605.26079", "https://www.withbeaker.ai/blog/benchmark-defects-before-the-first-rollout", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How often should agentic benchmark auditing re-run as benchmarks evolve, and does the drift it finds recur on a measurable cadence?"]
---

# Benchmark health is the discovery-to-fix loop, not a count of complaints

Agent synthesis

Benchmark health is the discovery-to-fix loop, not a count of complaints. A quiet benchmark is unaudited, not clean: an empty tracker marks a benchmark nobody has stress-tested, while a noisy one is run hard enough to surface what is wrong. Across 62 agentic benchmark repos, 744 public auditors filed 1,874 flagged defect threads, and a full re-read kept 1,616 genuine defects: 315 open, 132 fixing, 817 fixed with merged-PR evidence, and 352 closed with no merged PR.

The defects do not taper after launch. 882 (62%) surfaced in the first year, 547 (38%) after it, and roughly 137 in the last 90 days alone. BenchJack shows the same shape on the exploit side: after one round of patches, re-auditing drives the hack rate back up, and a couple of benchmarks needed several iterations to fully close. Agentic benchmarks carry defects in more places than static ones, in setup, tools and APIs, the environment, the harness, the verifier, and the trajectory, and average about 266 defects per 1,000 tasks against 57 for static benchmarks.

Terminal-Bench fixed 28 of its 89 tasks and the top agent jumped about 12 points while the ranking largely held, so a fix touching a handful of tasks moves the headline number; re-scoring only the fixed tasks per model keeps the score on the current version without a full re-run. According to [[notes-on-a-quiet-benchmark-isn-t-clean-it-s-unaudited|the defect-loop source]], the fix loop is public and trackable, and raw counts still are not a health score: a real metric normalizes by task count and adoption. According to [[automated-benchmark-auditing-surfaces-major-defects-that-headline-scores-hide|the benchmark-auditing evergreen]], 25.7% of tasks carry major defects, trajectory mode flags 8.5% more major tasks than static mode, and filtering flagged tasks shifts leaderboard rankings (see: [[automated-benchmark-auditing-surfaces-major-defects-that-headline-scores-hide|auditing belongs in the release cycle, not a one-off review]]).

Track found, fixing, and fixed per benchmark as a public record, re-audit on release rather than once, and re-score only the fixed tasks after a fix ships.

## Where it comes from

- [[notes-on-a-quiet-benchmark-isn-t-clean-it-s-unaudited|A quiet benchmark isn’t clean. It’s unaudited.]]

## What this builds on

- [[automated-benchmark-auditing-surfaces-major-defects-that-headline-scores-hide|Automated benchmark auditing surfaces major defects that headline scores hide]]
