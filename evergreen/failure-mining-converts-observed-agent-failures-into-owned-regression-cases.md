---
type: "evergreen"
title: "Failure mining converts observed agent failures into owned regression cases"
created_at: "2026-12-19T18:09:33Z"
updated_at: "2026-12-19T18:09:33Z"
inputs: ["notes-on-your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk", "repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide"]
provenance_urls: ["https://dev.to/raju_dandigam/your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk-1moc", "https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do teams turn intermittent trajectory failures into regression eval cases, and how does the scenario-replay approach scale to long-horizon agent runs?"]
---

# Failure mining converts observed agent failures into owned regression cases

Agent synthesis

Failure mining converts observed agent failures into owned regression cases through a bounded review boundary, not an automatic data pipe. An eval set holding the same twelve examples while production gains new tools, new phrasings and a 30%-of-traffic fallback goes green on a stale snapshot; the fix is a loop where production teaches the suite. According to [[notes-on-your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk|the failure-mining source]], the loop runs observed run -> candidate -> human review -> sanitization -> eval case -> CI -> release comparison.

The mechanism has four controls. First, a failure candidate is a bounded triage record, not a copy of the production conversation: intent, terminal outcome, first failure role, tool sequence, reason code and a restricted source pointer. Second, candidates are mined across intent and workflow, tool and failure role, recovery versus escalation, trajectory shape, version and severity, and a sha256 trajectory signature groups repeated symptoms for human review without proving shared cause. Third, only reviewed cases promote, through a checklist that confirms the failure is real, finds the smallest reproducible input, strips personal and transient data, labels expected tool behavior and outcome, and assigns an owner plus a review date. Fourth, cases carry provenance and a review clock in EvalCaseMetadata (promotedFrom, owner, addedAt, reviewAfter, intent, firstFailureRole), and the suite retires cases whose feature, schema or expected behavior is gone.

The repeat-scenario argument becomes an operating discipline. In [[repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide|the intermittent-failure note]], one pass hides a failing trajectory; the failure-mining loop makes that a durable, owned case instead of a one-off fix that next quarter's traffic re-triggers. The scenario-replay rhythm (run the same starting scenario 20 or more times and score across paths) supplies the per-scenario evidence; the failure-mining loop supplies the promotion queue, the dedup, the review boundary, the provenance clock and the retirement rules that keep the suite honest over time.

A funnel metric closes the loop: candidates detected, candidates reviewed, cases accepted, duplicates rejected, cases retired. A sudden drop between detection and review signals an ownership problem, not an agent-quality improvement, and coverage is tracked by intent, failure role and age, not by raw case count. Start with the last ten meaningful incidents, group them, sanitize representatives, and give every case an owner and a review clock; the suite then stays a teaching instrument rather than a stale green light (see: [[repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide|repeated scenario passes expose intermittent trajectory failures]]).

## Where it comes from

- [[notes-on-your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk|Your Agent Eval Set Is Rotting: Build a Failure-Mining Loop for Google ADK]]

## What this builds on

- [[repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide|Repeated scenario passes expose intermittent trajectory failures that single checks hide]]
