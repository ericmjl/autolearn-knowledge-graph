---
title: "GPT-4"
---

GPT-4 is a model used as an LLM judge in evaluations, showing position bias (preferring position A 65-75% of the time at equal quality), self-preference toward its own outputs, and lower susceptibility to padded length than weaker models.

**Type:** Tool  
**Mentioned in:** 13 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "where GPT-4 almost never reached 80% agreement"
- [[Evergreen Notes/ground-truth-free-control-tasks-expose-judge-bias-that-blind-evaluation-hides|Ground-truth-free control tasks expose judge bias that blind evaluation hides]] — "position bias, which sits at 65-75% of verdicts for GPT-4 at equal quality"
- [[Source Notes/notes-on-detecting-proxy-gaming-in-rl-and-llm-alignment-via-evaluator-stress-tests|Notes on: Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests]] — "Tracking DPO against fixed GPT-4 judges on TL;DR summarization"
- [[Source Notes/notes-on-harness-engineering-for-self-improvement|Notes on: Harness Engineering for Self-Improvement]] — "STOP improved mean downstream performance with GPT-4 but degraded with weaker models like GPT-3.5 and Mixtral."
- [[Source Notes/notes-on-how-to-evaluate-an-ai-agent-before-production|Notes on: How to evaluate an AI agent before production]] — "even GPT-4 gave the same verdict after swapping order in only ~65% of cases"
- [[Source Notes/notes-on-llm-judge-bias-and-reliability-learnixo|Notes on: LLM Judge Bias and Reliability \| Learnixo]] — "position bias (GPT-4 judge prefers position A 65-75% of the time at equal quality)"
- [[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]] — "a GPT-4 judge over-rewarding GPT-4 outputs"
- [[Source Notes/notes-on-self-preference-bias-in-llm-as-a-judge|Notes on: Self-Preference Bias in LLM-as-a-Judge]] — "GPT-4 exhibits a significant degree of self-preference bias"
- [[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]] — "GPT-4 as judge costs 2-5 seconds and $0.01-0.03 per request"
- [[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]] — "GPT-4 with chain-of-thought prompting solved only 4% of Game of 24 tasks"
- [[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]] — "while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93"
- [[Source Notes/notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Notes on: Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]] — "GPT-4 systematically rates GPT-4 outputs higher than humans rate them, and the effect correlates with perplexity: judges prefer text that is statistically familiar to them."
- [[Evergreen Notes/optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]] — "direct GPT-4 scored 89.6% at $1.93"

## Relations

- contrasts with [[Entities/Concept/retry-loops|retry loops]] — "calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93 and a simple retry loop scored 92.0% at $2.51" ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- evaluated on [[Entities/Dataset/game-of-24|Game of 24]] — "GPT-4 with chain-of-thought prompting solved only 4% of Game of 24 tasks" ([[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]])
- evaluated on [[Entities/Dataset/humaneval|HumanEval]] — "On the HumanEval coding benchmark, LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93 and a simple retry loop scored 92.0% at $2.51." ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- evaluated on [[Entities/Dataset/humaneval|HumanEval]] — "on HumanEval, LATS scored 88.0% at $134.50 per run while direct GPT-4 scored 89.6% at $1.93" ([[Evergreen Notes/optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]])
- measured by [[Entities/Metric/cost|cost]] — "On the HumanEval coding benchmark, LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93" ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- measured by [[Entities/Metric/human-agreement|human agreement]] — "The 2024 "Trust or Escalate" paper generalizes the pattern: cheaper judges first, stronger ones only when needed, with statistical guarantees of human agreement, in a Chatbot Arena subset where GPT-4 almost never reached 80% agreement." ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])
- measured by [[Entities/Method/kappa|kappa]] — "a GPT-4 judge over-rewarding GPT-4 outputs scored 50 production outputs with kappa 0.31 against a human expert" ([[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]])
- contrasts with [[Entities/Method/lats|LATS]] — "LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93" ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- contrasts with [[Entities/Method/lats|LATS]] — "LATS scored 88.0% at $134.50 per run while direct GPT-4 scored 89.6% at $1.93" ([[Evergreen Notes/optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]])
- contrasts with [[Entities/Method/tot|ToT]] — "including 74% success with ToT versus 4% for GPT-4 with chain-of-thought prompting on Game of 24" ([[Source Notes/notes-on-tree-of-thoughts-deliberate-problem-solving-with-large-language-models|Notes on: Tree of Thoughts: Deliberate Problem Solving with Large Language Models]])
- improved on by [[Entities/Tool/halugate|HaluGate]] — "GPT-4 as judge costs 2-5 seconds and $0.01-0.03 per request with low explainability, plus position bias, verbosity bias, self-preference, and inconsistency; HaluGate runs 76-162ms on CPU with high explainability." ([[Source Notes/notes-on-token-level-truth-real-time-hallucination-detection-for-production-llms|Notes on: Token-Level Truth: Real-Time Hallucination Detection for Production LLMs]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
