---
type: "source-note"
title: "Notes on: Three kinds of evals: continuous, deep, and shadow: Mohith G"
raw: "three-kinds-of-evals-continuous-deep-and-shadow-mohith-g"
url: "https://mohithg.com/writing/continuous-vs-deep-vs-shadow-evals.html"
created_at: "2026-12-19T12:02:11Z"
updated_at: "2026-12-19T12:02:11Z"
---

# Notes on: Three kinds of evals: continuous, deep, and shadow: Mohith G

- Source: [[three-kinds-of-evals-continuous-deep-and-shadow-mohith-g]]
- Link: <https://mohithg.com/writing/continuous-vs-deep-vs-shadow-evals.html>

## What it says

Mohith G argues that reliable LLM products run three eval loops at different cadences instead of one fixed bench: continuous CI evals on every PR (20-100 fast cases, block merge on a pass-rate drop), deep release evals weekly and before releases (500-5000 cases, dashboard plus release block), and continuous shadow evals sampling 1-10% of production traffic in real time. Shadow flags flow into the CI and deep benches: a failing real-traffic case becomes a deep-bench regression test and, for critical failure modes, a CI case. The synth-loops feed each other: CI catches known regressions before merge, deep catches subtle ones before release, shadow catches reality after release, and the synthetic benches grow organically from shadow flags.

## Claims drawn from this source

- **Reliable LLM products run three eval loops at different cadences.** Continuous (CI) on every PR, deep (release) weekly and before releases, shadow (production) continuously in real time. Conflating them either over-invests in one loop or leaves gaps that regressions slip through.
- **The CI bench must stay small and fast.** 50-100 fast structural checks, ~30s runtime, block merge if pass rate drops more than 2 points; aimed at 5 minutes max so engineers actually run it before merging.
- **The deep eval is the broad full bench, run weekly and before releases.** 1000+ cases including LLM-as-judge; nightly plus manual before release; dashboard alert on pass-rate drop and block release on a large drop; too expensive for every PR.
- **The shadow eval is the highest-leverage loop.** Continuous, samples 1-10% of production traffic (5% in the concrete setup), LLM-as-judge against a production rubric, pages when the rolling 1h pass rate drops below threshold.
- **Shadow catches what synthetic benches miss.** Distribution shift in user behavior, quality drift from upstream changes, subtle regressions that trip in real traffic but not the synthetic bench, and quality variation across user segments.
- **Shadow flags should flow into CI and deep benches.** When the shadow eval flags a failing real-traffic case, add it to the deep bench; if critical, also add it to CI with a fast check; investigate why the synthetic benches missed it.
- **The common failure is shadow eval without action.** Teams set up shadow evals, watch the dashboard occasionally, and never act on the data; the shadow eval needs alerts and an owner or it is decoration.
- **The three loops should not test the same cases.** CI tests known critical regressions, deep tests broad quality, shadow tests production reality; running the same 100 cases in all three is one loop pretending to be three.
