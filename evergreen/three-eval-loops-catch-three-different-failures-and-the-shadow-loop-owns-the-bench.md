---
type: "evergreen"
title: "Three eval loops catch three different failures, and the shadow loop owns the bench"
created_at: "2026-12-19T12:11:19Z"
updated_at: "2026-12-19T12:11:19Z"
inputs: ["notes-on-three-kinds-of-evals-continuous-deep-and-shadow-mohith-g", "closing-the-shadow-to-bench-loop-keeps-eval-coverage-current"]
provenance_urls: ["https://mohithg.com/writing/continuous-vs-deep-vs-shadow-evals.html", "https://mohithg.com/writing/eval-datasets-that-hold-up.html", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do shadow-set flags get triaged into bench cases in practice, and how does bench versioning stay attributable?"]
---

# Three eval loops catch three different failures, and the shadow loop owns the bench

Agent synthesis

The three eval loops need different owners if they are to catch different failures. CI blocks merge on a small pass-rate drop, the deep bench runs nightly to trend quality, and the shadow eval samples production traffic in real time; each loop exists because the others cannot see its problem. In [[notes-on-three-kinds-of-evals-continuous-deep-and-shadow-mohith-g|the Mohith G source]], each shadow flag becomes a deep-bench regression test, and a critical failure mode also becomes a fast CI check. The shadow loop also needs alerts and a named owner, or it is decoration: the team watches a dashboard and acts on nothing. In [[closing-the-shadow-to-bench-loop-keeps-eval-coverage-current|the shadow-to-bench note]], stale cases retire and flags enter as versioned bench cases. The cadence rule comes from [[notes-on-three-kinds-of-evals-continuous-deep-and-shadow-mohith-g|the Mohith G source]]: the CI bench stays small and fast, the deep bench stays broad, and the shadow bench stays real. The benches grow organically from real failures, and the shadow eval becomes the long tail of unanticipated ones (see: [[closing-the-shadow-to-bench-loop-keeps-eval-coverage-current|closing the shadow-to-bench loop keeps eval coverage current]]). Build the three loops with different sizes, cadences, and owners, and wire each shadow flag into the next bench generation.

## Where it comes from

- [[notes-on-three-kinds-of-evals-continuous-deep-and-shadow-mohith-g|Three kinds of evals: continuous, deep, and shadow: Mohith G]]

## What this builds on

- [[closing-the-shadow-to-bench-loop-keeps-eval-coverage-current|Closing the shadow-to-bench loop keeps eval coverage current]]
