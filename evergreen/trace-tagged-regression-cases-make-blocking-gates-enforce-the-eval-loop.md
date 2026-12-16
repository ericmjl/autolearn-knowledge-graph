---
type: "evergreen"
title: "Trace-tagged regression cases make blocking gates enforce the eval loop"
created_at: "2026-12-16T04:09:52Z"
updated_at: "2026-12-16T04:09:52Z"
inputs: ["notes-on-continuous-evaluation-for-ai-agents-from-offline-evals-to-production-monitoring", "eval-suites-stay-honest-when-production-failures-feed-back-into-them", "repeated-scenario-passes-graduate-into-tiered-regression-gates"]
provenance_urls: ["https://contextqa.com/blog/continuous-evaluation-for-ai-agents-from-offline-evals-to/", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://it-blue.com/blog/agent-evals-in-ci", "https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do online judges and online-flagged traces feed the tiered regression gates over time, and who owns the promotion path from flagged production trace to offline case?"]
---

# Trace-tagged regression cases make blocking gates enforce the eval loop

Agent synthesis

Blocking release gates only work when every failed production conversation becomes a replayable regression case tagged with its trace ID. The mechanism is a loop: production traces carry the user turns, retrieved context, tool calls, and the agent response; triage labels the correct behavior, masks sensitive data, and appends the case to the golden set with an expected outcome and a judge rubric. In [[notes-on-continuous-evaluation-for-ai-agents-from-offline-evals-to-production-monitoring|the ContextQA source]], each case is tagged trace:<id>, the judge is calibrated weekly against human labels because it drifts as prompts and models change, and a 1 to 5 percent sample of live traffic gets scored daily with the same judges.

Set beside [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|the eval-honesty note]], the added mechanics are the release gate itself. Gates must block, never stay advisory: task success rate, tool call accuracy, hallucination rate, p95 latency, and cost per task get separate thresholds, not one blended quality score, and previously failed production cases move to zero tolerance, so a regression on an escaped conversation fails the pipeline even when the aggregate stays green. The drift check runs 30 scenarios across three versions (baseline, prompt tweak, model swap) with three repeats each, 270 CI runs, where the spread between repeats tells the gate how much margin the thresholds need.

The promotion path is the point: a 24-hour rolling score that drops below baseline alerts, the team triages the flagged failures with root cause analysis, labels and masks the trace, tags the case with its trace ID, and adds it to the offline set with the next sprint; stale cases testing retired flows get pruned quarterly, so the same failure never ships twice. Calibration rides the same loop: the judge reruns against fresh human labels whenever the rubric, the judge model, the harness, or the agent behavior changes, and every release gate enforces the same scorers that production scoring feeds. (see: [[repeated-scenario-passes-graduate-into-tiered-regression-gates|repeated scenario passes graduate into tiered regression gates]])

## Where it comes from

- [[notes-on-continuous-evaluation-for-ai-agents-from-offline-evals-to-production-monitoring|Continuous Evaluation for AI Agents: From Offline Evals to Production Monitoring]]

## What this builds on

- [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]]
- [[repeated-scenario-passes-graduate-into-tiered-regression-gates|Repeated scenario passes graduate into tiered regression gates]]
