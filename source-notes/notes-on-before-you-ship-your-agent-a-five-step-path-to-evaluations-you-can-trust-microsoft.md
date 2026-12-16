---
type: "source-note"
title: "Notes on: Before You Ship Your Agent: A Five-Step Path to Evaluations You Can Trust | Microsoft Community Hub"
raw: "before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust-microsoft"
url: "https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust/4532311"
created_at: "2026-12-16T08:02:42Z"
updated_at: "2026-12-16T08:02:42Z"
---

# Notes on: Before You Ship Your Agent: A Five-Step Path to Evaluations You Can Trust | Microsoft Community Hub

- Source: [[before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust-microsoft]]
- Link: <https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust/4532311>

## What it says

The post walks through five steps for evaluating production agents, from Microsoft Foundry's observability team: multi-turn session-level evaluators, auto-generated task-specific rubrics, a user-simulator scoring rubric (USR-8), MinHash farthest-first diversity sampling of production traces, and standardized benchmarks run against your own deployment. Each step ships with a published validity study, and the post's core message is that the evaluation stack itself must be measured, not just the agent.

## Claims drawn from this source

- **Score the session, not the turn.** The unit of analysis for agents is the multi-turn session, not the single response; averaging turn-level scores can actively mislead, because a session that failed the user reads as a pass.
- **Gate on Task Completion and Customer Satisfaction, trend on Groundedness.** Task Completion and CSAT reach strong agreement with ground truth and low run-to-run variance across four independent runs and six judge models, so they can serve as single-pass release gates; Groundedness is the hardest of the four and smaller judges collapse its hallucinated cluster, so it should be an aggregate trend signal with a frontier reasoning judge, with low-scoring sessions routed to human review.
- **Measure the evaluator, not just the agent.** Every evaluator ships with a published quality study (accuracy, reliability, cross-judge robustness), and the per-judge ablation tells engineers which category of caveat they are dealing with: a miscalibrated threshold on a CSAT score is fixable by re-tuning the cutoff, while Groundedness with a smaller judge is a judge-replacement decision, not a threshold fix.
- **Auto-generated rubrics adapt to the agent's task.** The auto-generated rubric evaluator takes the agent definition and examples and produces a weighted score with per-dimension explanations, aligned with reference signals at the case level and consistent with ground-truth oracle rankings; a large fraction of expert-authored rubrics is automatically generated, with high reliability and separability.
- **USR-8 separates simulator behavior from prose style.** Eight orthogonal metrics score a user simulator: clarity, relevance, steering (the no-coaching guard rail), responsiveness, consistency, persona fidelity, and realism; across 1,200 scored conversations in airline customer service, SRE incident triage, and legal contract review, the Foundry simulator scored at or near ceiling on every behavioral metric, with realism the one gap, closed by a focused prompt revision. Most of the gap lives in the prompt policy, not the orchestration code.
- **Diversity sampling beats uniform random for evaluation corpora.** MinHash signatures with farthest-first traversal select a subset that covers as much of the input space as possible, server-side with no LLM or embedding calls, completing in under a minute on typical trace pools; on 5,000 WildChat traces with 100 selected, diversity sampling produced higher lexical diversity and larger vocabulary than uniform random, LLM judges preferred the diversity-sampled subset most of the time, and fine-tuning on it converged faster with comparable held-out generation quality.
- **Match the sampler to the downstream use.** Reach for diversity sampling when breadth of behavior drives downstream quality, evaluation suites, rubric generation, fine-tuning corpora; reach for a uniform sample when faithful production-frequency representation matters, latency profiling, error-rate estimation, distribution-level SLA checks.
- **Benchmarks must run against your own deployment.** Standardized open-source benchmarks (GPQA Diamond, BIG-Bench Hard, MuSR, TruthfulQA, BBEH, AIME 2025) run against your own deployment with your judge model and configuration, pinned for reproducibility, with the delta after a prompt or model-version change treated as the signal rather than the absolute score; one or two reasoning-heavy benchmarks, GPQA Diamond or MuSR as good defaults, are the practical release-gate choice.
