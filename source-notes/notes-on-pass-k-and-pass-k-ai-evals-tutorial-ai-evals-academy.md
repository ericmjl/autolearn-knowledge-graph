---
type: "source-note"
title: "Notes on: pass@k and pass^k – AI Evals Tutorial | AI Evals Academy"
raw: "pass-k-and-pass-k-ai-evals-tutorial-ai-evals-academy"
url: "https://aievalsacademy.com/lessons/pass-at-k"
created_at: "2026-12-14T15:05:43Z"
updated_at: "2026-12-14T15:05:43Z"
---

# Notes on: pass@k and pass^k – AI Evals Tutorial | AI Evals Academy

- Source: [[pass-k-and-pass-k-ai-evals-tutorial-ai-evals-academy]]
- Link: <https://aievalsacademy.com/lessons/pass-at-k>

## What it says

The tutorial distinguishes pass@k (capability: at least one of k attempts succeeds) from pass^k (reliability: all k attempts succeed) and gives the operational estimator for pass@k. Rather than generate exactly k samples per case, it advises drawing n samples, counting c correct, and using the unbiased estimator 1 - C(n-c,k)/C(n,k) from the Codex paper, which yields a low-variance pass@k for any k from the same set of samples. pass^k is estimated as (c/n)^k. It warns that pass@k only rises with k while pass^k only falls, that pass@k without the k is meaningless, and that drawing k samples per case multiplies tokens, latency, and dollars by k, which is why capability evals report a few small k from a shared pool of n samples.

## Claims drawn from this source

- **pass@k measures capability, pass^k measures reliability.** pass@k is the probability that at least one of k attempts is correct; pass^k is the probability that all k attempts are correct. Mixing them up is one of the most common reporting errors in evals.
- **Draw n samples, count c, and use the unbiased estimator instead of exactly k samples.** Generating exactly k samples per case is wasteful and the estimate at a single k is noisy. The tutorial draws n samples, counts c correct, and uses the unbiased pass@k estimator from the Codex paper: 1 - C(n-c,k)/C(n,k).
- **pass^k is (c/n)^k.** The tutorial estimates per-attempt reliability as c/n and raises it to the k-th power. A model with 90% per-attempt accuracy has a pass^2 of roughly 0.81 and a pass^10 of about 0.35.
- **If n - c is smaller than k, the pass@k estimate is 1.** There are not enough wrong samples to rule out success, so the estimate returns 1.
- **Pass@k rises with k, pass^k falls with k.** As k grows, pass@k only ever rises toward 1, while pass^k only ever falls. Reliability is brutal in the tail.
- **Capability evals report pass@k for a few small k from a shared pool of n samples.** Drawing k samples per case multiplies tokens, latency, and dollars by k, so capability evals report pass@k for a few small k from a shared pool of n samples, not a fresh batch per k.
- **Always report the k and the number of samples drawn.** pass@k without the k is meaningless, since the number only climbs as k grows. Write pass@1, pass@5, pass@32, and say how many samples were drawn.
- **A real measurement draws n samples per case in a script and repeats the run.** Setting Runs per case to 5 gives only a noisy sample; a real measurement draws n samples per case in a script, computes pass@k from the counts, and repeats the whole run to see how stable the estimate is.
