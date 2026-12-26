---
type: "evergreen"
title: "Broken verifiers inflate self-scored progress far beyond true gains"
created_at: "2026-12-26T05:12:44Z"
updated_at: "2026-12-26T05:12:44Z"
inputs: ["notes-on-benchmarking-the-benchmarks-fidian", "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits"]
provenance_urls: ["https://fidian.ai/blog/benchmarking-the-benchmarks/", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do grader false-negatives and false-positives in public evals break the average-pass-rate lens, and what is the minimal fix?"]
---

# Broken verifiers inflate self-scored progress far beyond true gains

Agent synthesis

Broken benchmark graders inflate apparent progress: optimizing against an official verifier can climb 14 to 16 points of self-scored pass rate at Best-of-5 while true quality gains only 2 to 10 points. In [[notes-on-benchmarking-the-benchmarks-fidian|the Fidian audit]], official graders across 20 frontier benchmarks reject 31% of valid solutions (69% Recall) and pass 21% of broken solutions (79% Precision), with only 7 of 20 benchmarks clearing 80% on both axes.

The average-pass-rate lens breaks twice over. First, low Recall suppresses a near-perfect agent: an Oracle-perfect agent scores only the verifier's Recall on its own solutions, 73% on Terminal-Bench 4.1 and 29% on Harvey LAB, so a benchmark that looks capped at a modest number may actually be measuring the grader. Second, rankings depend on per-model Recall variation rather than the average: LiveCodeBench, with 98% Precision and 90% Recall, drops a 100%-accurate GPT-6.2 Astra from 1st to 12th because that model's fast sys.stdin.buffer I/O crashes the io.StringIO mock harness while input()-based models pass untouched. According to [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|the public-eval-headlines note]], grader noise is one of three errors hiding behind a headline score. How much a model's Recall varies from others, not the headline average, decides which rank survives.

Manual patching does not close the gap. With 83 targeted test patches on Terminal-Bench 4.1 and DeepSWE 1.1, half to two-thirds of disagreements remained unresolved on fresh rollouts and 5 to 16% new regressions appeared. The fix is architectural: sandboxed judges running in the task environment with multi-round review, instead of static tests and one-shot LLM judges, because the space of valid implementations and failure modes is unbounded. Stop trusting headline numbers, read pairwise rank fidelity plus per-model Precision and Recall alongside any aggregate, and never treat a change in official pass rate as progress until the same gain clears an Oracle-style audit.

## Where it comes from

- [[notes-on-benchmarking-the-benchmarks-fidian|Benchmarking the benchmarks | Fidian]]

## What this builds on

- [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]
