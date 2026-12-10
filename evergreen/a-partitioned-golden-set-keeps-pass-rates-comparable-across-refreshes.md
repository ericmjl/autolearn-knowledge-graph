---
type: "evergreen"
title: "A partitioned golden set keeps pass rates comparable across refreshes"
created_at: "2026-12-10T13:10:38Z"
updated_at: "2026-12-10T13:10:38Z"
inputs: ["notes-on-golden-eval-datasets-rot-how-to-keep-yours-honest", "golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases"]
provenance_urls: ["https://usqrd.com/insights/golden-eval-datasets-rot", "https://openrouter.ai/blog/tutorials/building-a-golden-eval-dataset-from-production-traffic/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do teams keep pass-rate comparability across quarterly golden-set refreshes so a deploy gate does not silently re-baseline?"]
---

# A partitioned golden set keeps pass rates comparable across refreshes

Agent synthesis

A golden set keeps its pass rate comparable across refreshes by partitioning the set into a stable regression core and a rolling fresh slice, so a quarterly refresh adds coverage without rewriting history.

The mechanism is comparability. According to [[notes-on-golden-eval-datasets-rot-how-to-keep-yours-honest|the rot source note]], a golden set decays from the day it freezes: the world changes so labels go stale, the prompt evolves past the examples it was scored against, and human labels drift as the implicit rubric shifts. The cadence that keeps the decay visible is weekly triage of new candidate cases from production traffic, a monthly versioned refresh into the rolling slice, and a quarterly audit of a sample of old labels against the current standard. A deliberate core change is a schema migration: bump the dataset version, document what changed and why, re-baseline, and show a marked discontinuity on the historical chart. A core that changes silently is a gate whose meaning moved under it.

According to [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|the golden-sets note]], the set should come from production traffic, hold reviewed expected outputs, and refresh on a schedule so the Git history makes a pass-rate move attributable. What the two notes together add is the rule that a 88% from March and an 88% from June measure different things once the dataset version moved, and that a refresh of the rolling slice is free while a core change is a declared event with its own version boundary.

Keep the core small and deliberate, feed the rolling slice from the weekly triage, audit a random sample of old labels every quarter, and never compare two scores without confirming the dataset version matched (see: [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|a golden set built from production traffic beats a benchmark built from imagined edge cases]]).

## Where it comes from

- [[notes-on-golden-eval-datasets-rot-how-to-keep-yours-honest|Golden Eval Datasets Rot: How to Keep Yours Honest]]

## What this builds on

- [[golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]]
