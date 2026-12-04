---
type: "evergreen"
title: "Eval suites stay honest when production failures feed back into them"
created_at: "2026-11-28T10:01:21Z"
updated_at: "2026-12-04T01:08:00Z"
inputs: ["notes-on-agent-observability-the-complete-guide-for-2026-articles-braintrust", "eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier", "notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive", "notes-on-how-to-build-agent-evals-from-traces"]
provenance_urls: ["https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/"]
refutation_status: "untested"
answers_questions: ["When the eval suite drives routing, how do you keep the suite itself honest as the workload drifts?", "What sampling strategies does production judge-drift monitoring actually use, and which trace signals catch it early?", "How does the failure taxonomy from eval error analysis stay current as agent products evolve?"]
created: "2026-11-28T10:01:21Z"
date: "2026-11-28"
---
Agent synthesis

Eval suites stay honest when production failures feed back into them, and the honesty depends on what you sample and what you promote. Offline evals run the app on a fixed set before release and answer whether a change broke known behavior; online evals score live traces after launch and answer what is happening to users right now. The mechanism is the loop: an online score drops or a user complains, you read the failing traces, you add those cases to the offline dataset, you fix the prompt or pipeline, and the offline run now guards against the same failure.

Sampling is the cost lever. Evaluator matches traces by event type, name and properties, and a sampling percentage sets how many matches get scored. The recipe that keeps cost bounded: 100% under 1K events a day, 25 to 50% for 1K to 10K, and 5 to 25% above that, with Python evaluators at 100% while LLM judges ride the sample, because every LLM evaluation costs model calls. Online evaluators run asynchronously after ingestion, so scores arrive late and cannot block a bad response in flight; checks that must happen during execution, such as guardrails, stay client-side. Offline golden sets only protect against failures someone already imagined, which is why the loop, not the initial set, is what keeps the suite honest.

Promotion is the move that keeps a taxonomy current. After a confirmed production failure, you redact the trace and add it to the regression suite; the suite grows by confirmed evidence, not by speculation. A capability eval graduates into a regression case once the behavior stabilizes, and the test metadata keeps the distinction visible so teams know which failures block release. A judge calibrated against a stale agent is an unvalidated judge, so calibration reruns whenever the rubric, the judge model, the harness, the mappings, or the agent behavior changes; that rerun is what turns the gate into a living instrument rather than a launch-week photograph. The experiment that proves the fix keeps the dataset and the evaluators frozen while only the agent version changes, so a failure-only dataset cannot mistake a breaking candidate for a fixing one: passing cases ride along beside the new regression examples. Segment results by workflow, tool, risk level, language, agent version, and failure category, because a single average can hide a serious regression in a small but important slice.

Start with a small offline set before launch, add online scoring on a sample of traces for the failure modes you fear most, alert on sustained changes and read the traces behind every alert, promote confirmed failures into the dataset alongside their passing counterparts, rerun the suite and the judge calibration whenever the rubric or model changes, and let every merge gate run the same scorers that online scoring feeds. The loop turns a dashboard into a regression suite (see: a public headline earns trust only inside your own gated harness).

## Where it comes from

- [[notes-on-agent-observability-the-complete-guide-for-2026-articles-braintrust|Agent observability: The complete guide for 2026 - Articles - Braintrust]]
- [[notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Online vs offline evaluation for LLM apps | HoneyHive]]
- [[notes-on-how-to-build-agent-evals-from-traces|How to build agent evals from traces]]

## What this builds on

- [[eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|Eval-driven model routing keeps agents on the cost-accuracy frontier]]

## Referenced by

- Extended by [[eval-driven-model-routing-keeps-agents-on-the-cost-accuracy-frontier|Eval-driven model routing keeps agents on the cost-accuracy frontier]]: Note B builds on the eval-suite idea and adds a new scope: routing/model-selection decisions judged against that suite for cost-accuracy.

## Entities mentioned

- [[Entities/Concept/agent-behavior|agent behavior]] (Concept)
- [[Entities/Concept/calibration|calibration]] (Concept)
- [[Entities/Concept/offline-evals|offline evals]] (Concept)
- [[Entities/Concept/online-evals|online evals]] (Concept)
- [[Entities/Concept/production-failure|production failure]] (Concept)
- [[Entities/Concept/regression-suite|regression suite]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/python-evaluators|Python evaluators]] (Method)
