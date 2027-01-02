---
type: "evergreen"
title: "Verifier debt needs a re-validation discipline, not a green pass"
created_at: "2027-01-02T16:08:55Z"
updated_at: "2027-01-02T16:08:55Z"
inputs: ["notes-on-verifier-debt-how-tests-eval-harnesses-llm-judges-and-agents-md-files-go-stale-and-how-to", "a-fixed-verifier-goes-stale-as-the-harness-evolves"]
provenance_urls: ["https://orangepro.ai/blog/verifier-debt", "https://arxiv.org/html/2610.17609v1", "https://arxiv.org/html/2608.24804v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How often should verifier accuracy estimates be re-fit as the actor and task distribution drift, and what is the failure mode when staleness outlives the estimate?"]
---

# Verifier debt needs a re-validation discipline, not a green pass

Agent synthesis

A green check says the check ran, not that it still measures the right thing, and verifier debt is the decay every test suite, harness, judge and instruction file accumulates once it ships. In [[a-fixed-verifier-goes-stale-as-the-harness-evolves|the stale-verifier note]], a verifier selected on the contrasts of one actor stops predicting the errors a later actor produces, so a fixed verifier is worse than none. The fix is co-evolution: a candidate verifier replaces the active one only when it wins on worst-family driving capacity, wins more held-out contrasts than it loses, and holds a regression tolerance on every existing family. In [[notes-on-verifier-debt-how-tests-eval-harnesses-llm-judges-and-agents-md-files-go-stale-and-how-to|the verifier-debt source]], the same decay shows up on the measurement side: Terminal-Bench 2.0 needed 28 of 89 tasks repaired after release and re-running 19 agents on the fixed version raised accuracy over 10 points; a V-JEPA 2 harness revision flipped 214 of 506 test labels while headline accuracy rose 2.6 points, and a majority-verdict gate missed 69 of the 214 changes including 43 regressions; a judge recalibrated on today's workflow lost to the previous judge on 16 diffs from earlier workflows even as it gained on 17 held-out diffs from the current one; and in 19 of 40 stale instruction-file runs the first check of a fix ran zero tests while reporting success. A re-validation discipline is the remedy: diff per-test verdicts on every harness change, re-run reference solutions and known-bad changes on a schedule, and put a last-validated date next to every pass rate. The two disciplines are one: re-fit the verifier on a schedule, and re-validate the harness with the same per-change verdict diff (see: [[a-fixed-verifier-goes-stale-as-the-harness-evolves|a fixed verifier goes stale as the harness evolves]]).

## Where it comes from

- [[notes-on-verifier-debt-how-tests-eval-harnesses-llm-judges-and-agents-md-files-go-stale-and-how-to|Verifier Debt: How Tests, Eval Harnesses, LLM Judges and AGENTS.md Files Go Stale, and How to Re-Validate Them]]

## What this builds on

- [[a-fixed-verifier-goes-stale-as-the-harness-evolves|A fixed verifier goes stale as the harness evolves]]
