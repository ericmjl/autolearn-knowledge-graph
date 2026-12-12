---
type: "evergreen"
title: "Private benchmarks pair sealed evaluation with sampled quality audits"
created_at: "2026-12-12T23:11:22Z"
updated_at: "2026-12-12T23:11:22Z"
inputs: ["notes-on-private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms", "transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval"]
provenance_urls: ["https://arxiv.org/html/2403.00393v1", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do transcript audits and sealed harnesses interact with private or non-public benchmark designs?"]
---

# Private benchmarks pair sealed evaluation with sampled quality audits

Agent synthesis

Private benchmarking pairs a sealed evaluation path with a sampled quality audit, so a score can be trusted without exposing the test set to the model. The model never sees the benchmark; the harness, the computation, and the audit each run on a separate side of a boundary. The structural move goes both ways: in [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|the sealed-harness note]], git history and egress are removed so the agent cannot fetch the fix, and in [[notes-on-private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms|the private-benchmarking source]] the test data itself is removed from the model completely.

The two families are complementary. Sealing the harness defends the run; sealing the benchmark defends the dataset. In [[notes-on-private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms|the private-benchmarking source]], the allowed designs are the trusted-owner API, the dataset-owner-hosted open model, the trusted third party, TEE confidential computing (Azure, Google, AWS Nitro), and secure multi-party computation such as EzPC, which leaks nothing beyond the results unless the cryptography breaks. Each design hides either the weights, the architecture, the dataset, or all three. Sealed harnesses work at the opposite end of the same pipeline: they defend the agent-side channels, the git history and network egress, against retrieval leakage.

The audit layer is what turns a hidden dataset into a meaningful score. In [[notes-on-private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms|the private-benchmarking source]], an auditor samples kappa points, tests each one, and declares the benchmark good with failure probability roughly (alpha/100)^kappa, so 100 sampled points give a 95% guarantee at about 0.006 failure. With a malicious owner, commitments and a zero-knowledge proof bind the audited benchmark to the evaluated one. This is the same shape as the transcript auditor in [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|the sealed-harness note]]: a separate, outcome-blind checker that never sees the verdict, here applied to the dataset rather than to the trajectory. The compounding rule: a score from a sealed, hidden benchmark means nothing unless the benchmark itself has been audited for quality and the audit binds to the run.

Run sealed, hidden benchmarks for capability measurement, and pair every private result with a sampled audit that binds the audited set to the evaluated set. Never report a hidden-benchmark score alone; report the audit alongside it.

## Where it comes from

- [[notes-on-private-benchmarking-to-prevent-contamination-and-improve-comparative-evaluation-of-llms|Private Benchmarking to Prevent Contamination and Improve Comparative Evaluation of LLMs]]

## What this builds on

- [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|Transcript audits and sealed harnesses separate capability from answer retrieval]]
