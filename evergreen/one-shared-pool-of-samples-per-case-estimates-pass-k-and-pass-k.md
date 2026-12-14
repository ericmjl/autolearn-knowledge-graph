---
type: "evergreen"
title: "One shared pool of samples per case estimates pass@k and pass^k"
created_at: "2026-12-14T15:14:22Z"
updated_at: "2026-12-14T15:14:22Z"
inputs: ["notes-on-pass-k-and-pass-k-ai-evals-tutorial-ai-evals-academy", "release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes"]
provenance_urls: ["https://aievalsacademy.com/lessons/pass-at-k", "https://pimento.cloud/en/blog/ai-agent-evaluation-before-production", "https://arxiv.org/html/2607.14890v1", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://sierra.ai/blog/benchmarking-ai-agents"]
refutation_status: "untested"
answers_questions: ["How do you operationalize pass^k estimation on production traces without re-running every case k times?"]
---

# One shared pool of samples per case estimates pass@k and pass^k

Agent synthesis

One shared pool of n samples per case estimates pass@k and pass^k without a fresh batch per k. Draw n per case, count c correct, and compute pass@k as 1 - C(n-c,k)/C(n,k) from the unbiased estimator, then pass^k as (c/n)^k. One pool serves every k, which keeps tokens, latency, and dollars flat instead of k times the single-k batch.

According to [[notes-on-pass-k-and-pass-k-ai-evals-tutorial-ai-evals-academy|the tutorial source]], the estimate returns 1 when n - c is smaller than k, because too few wrong samples rule nothing out; pass@k only rises toward 1 as k grows, while pass^k only falls, reaching roughly 0.81 at k equals 2 and about 0.35 at k equals 10 for a 90% per-attempt model. In [[release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|the release-gates note]], three attempts at 75% success pass together only about 42% of the time, and that arithmetic is the gate's receipt-side check; the shared-pool estimator turns it into a reusable statistic instead of a per-k experiment.

A reliability gate should run on the shared pool: n samples per case in a script, both metrics from the counts, a rerun to see how stable the number is, and the k and the sample count reported every time, since pass@k without k is meaningless. The cost savings buy more cases, which [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|the reliability-aware note]] pairs with end-state outcomes.

## Where it comes from

- [[notes-on-pass-k-and-pass-k-ai-evals-tutorial-ai-evals-academy|pass@k and pass^k – AI Evals Tutorial | AI Evals Academy]]

## What this builds on

- [[release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]]
- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]
