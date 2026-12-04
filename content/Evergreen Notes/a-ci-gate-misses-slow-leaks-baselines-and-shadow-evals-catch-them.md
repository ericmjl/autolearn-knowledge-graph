---
type: "evergreen"
title: "A CI gate misses slow leaks; baselines and shadow evals catch them"
created_at: "2026-11-30T08:04:35Z"
updated_at: "2026-11-30T08:04:35Z"
inputs: ["notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift", "a-public-headline-earns-trust-only-inside-your-own-gated-harness"]
provenance_urls: ["https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do teams maintain the eval gate when the failure taxonomy drifts as models and tools change?"]
links: [{"to": "a-public-headline-earns-trust-only-inside-your-own-gated-harness", "rel": "extends", "why": "Note A builds on Note B's gated-harness claim by adding the drift/slow-leak layer: baselines, shadow evals, trend watchers, and refresh cadence."}]
created: "2026-11-30T08:04:35Z"
date: "2026-11-30"
---
Agent synthesis

A green CI eval gate protects the moment of deploy, and nothing after it; baselines and shadow evals catch the slow leaks the gate cannot see. The deploy-time gate fails the build when pass rate drops below a bar, but a run can sit above 0.98 while exact match slides from 0.942 to 0.913 over successive releases, each step too small to trip the floor. The new source note splits the problem into cliffs and slow leaks and gives the machinery for the second kind: a known-good baseline captured when a release is blessed, a two-proportion z-test on rates and the SE of a difference for continuous metrics, a deterministic-hash shadow eval scoring 5% of live decisions off the hot path, and early-warning trend watchers on human override rate, confidence distribution, judge disagreement, and abstention. Failures from the shadow eval become new golden cases, so the suite hardens exactly where production is hardest.

The sampled evergreen argues that the internal gate is the only thing that turns a public benchmark headline into signal, and that the gate works through 60-80% error-analysis effort, a capability-vs-regression split, and full-turn grading of response, trajectory, and state. The new source note adds the missing half of that machine: the failure taxonomy behind the gate is a snapshot, and the system drifts under it. Production inputs shift, providers update models, prompt tweaks help tested cases and hurt untested ones, so the golden set ages while the gate stays green. The two inputs agree that the gate is the real artifact; only together do they say that the gate is a loop, not a check, with the taxonomy, the thresholds, and the golden set all on a refresh cadence.

The synthesis none of the two inputs states alone: the operational metrics the sampled gate already tracks (turns, tokens, latency, cost per task) become the same trend watchers the new drift layer runs on, so one instrumentation layer feeds both the quality gate and the drift alarm. The gate answers does this change regress, the shadow eval answers is the system worse than it was, and the 60-80% error-analysis budget buys both. Auto re-baselining is the one anti-pattern that breaks the loop: it lets drift become the new normal, so baselines refresh only when a release is deliberately validated as known-good. Pair the deploy-time gate with a known-good baseline and a 5% shadow eval, watch override, confidence, disagreement, and abstention trends, and refresh the golden set on a cadence (see: public eval headlines hide reliability, grader noise, and single-shot limits).

## Where it comes from

- [[notes-on-part-2-evals-as-a-deployment-gate-and-how-to-know-when-they-drift|Part 2: Evals as a deployment gate — and how to know when they drift]]

## What this builds on

- [[a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]]

## How it relates

- Extends [[a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]]: Note A builds on Note B's gated-harness claim by adding the drift/slow-leak layer: baselines, shadow evals, trend watchers, and refresh cadence.

## Entities mentioned

- [[Entities/Concept/auto-re-baselining|auto re-baselining]] (Concept)
- [[Entities/Concept/baselines|baselines]] (Concept)
- [[Entities/Concept/ci-eval-gate|CI eval gate]] (Concept)
- [[Entities/Concept/golden-set|golden set]] (Concept)
- [[Entities/Concept/known-good-baseline|known-good baseline]] (Concept)
- [[Entities/Method/shadow-eval|shadow eval]] (Method)
- [[Entities/Method/trend-watchers|trend watchers]] (Method)
- [[Entities/Method/two-proportion-z-test|two-proportion z-test]] (Method)
- [[Entities/Metric/exact-match|exact match]] (Metric)
- [[Entities/Metric/human-override-rate|human override rate]] (Metric)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
