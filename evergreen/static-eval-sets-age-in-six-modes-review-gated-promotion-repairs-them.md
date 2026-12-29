---
type: "evergreen"
title: "Static eval sets age in six modes; review-gated promotion repairs them"
created_at: "2026-12-29T22:05:41Z"
updated_at: "2026-12-29T22:05:41Z"
inputs: ["notes-on-your-agent-passes-evals-and-fails-in-production-here-s-why-2026", "failure-mining-converts-observed-agent-failures-into-owned-regression-cases", "weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest"]
provenance_urls: ["https://futureagi.com/blog/agent-passes-evals-fails-production-2026/", "https://dev.to/raju_dandigam/your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk-1moc", "https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.kunalganglani.com/blog/ai-engineering-evals-gates", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do drift signals (fallback rate spike, tool error rate, no-relevant-context retrieval, input length/language shift) route the weekly eval-set intake mechanically: what triggers the intake, and how fast does the loop react before the gold dashboard moves?"]
---

# Static eval sets age in six modes; review-gated promotion repairs them

Agent synthesis

Static eval sets age in six named modes; a reviewed promote-back loop repairs them.

The mechanism is the snapshot-river split. The eval set froze a hypothesis about what users would do, which tools would behave how, which prompts would ship, and which chunks the retriever would surface, and production moved every one of those hypotheses at different rates the day the set shipped. According to [[notes-on-your-agent-passes-evals-and-fails-in-production-here-s-why-2026|the Future AGI source]], dataset and user-distribution drift creep in weeks, tool-API and prompt drift land overnight, retrieval-corpus drift stays silent until a re-index, and agent-step compounding is structural: eight tool calls at 0.95 per-step success land at 0.66 per session. A static set cannot encode a hypothesis production has not surfaced yet, so a bigger set does not fix the snapshot.

The repair is a five-step engineer-owned loop. According to [[notes-on-your-agent-passes-evals-and-fails-in-production-here-s-why-2026|the Future AGI source]], failing traces get clustered with HDBSCAN, scored with a four-dimensional judge (factual grounding, privacy and safety, instruction adherence, optimal plan execution, each 1 to 5), and the hardest 3 to 10 percent of traces get promoted into the offline set with route tags and rubric labels. CI re-gates the new entries under the pinned rubric, and prompts optimize on the expanded set. The cadence is weekly on active products, with drift visible in two to three weeks on fast-moving agents. The intake fires on drift rather than on the calendar, matching the four signals in [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|the weekly-intake evergreen]]: a fallback or deflection spike, a tool-error-rate jump, a rise in no-relevant-context retrieval, and a length-or-language shift in inputs.

The lifecycle discipline comes from [[failure-mining-converts-observed-agent-failures-into-owned-regression-cases|the failure-mining note]]: candidates stay bounded triage records: intent, terminal outcome, first failure role, tool sequence, reason code, and a restricted source pointer. Only reviewed cases promote, and cases carry an owner and a review clock. The suite retires cases whose feature, schema, or expected behavior is gone, timed to the review clock, so the promotion loop keeps the suite honest over time rather than turning it into a release gate.

Name the owner of each promote step, start with the last ten meaningful incidents, cluster and score them, promote the hardest traces with labels and review clocks, and review the intake against the drift signals rather than the calendar alone.

## Where it comes from

- [[notes-on-your-agent-passes-evals-and-fails-in-production-here-s-why-2026|Your Agent Passes Evals and Fails in Production. Here's Why. (2026)]]

## What this builds on

- [[failure-mining-converts-observed-agent-failures-into-owned-regression-cases|Failure mining converts observed agent failures into owned regression cases]]
- [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|Weekly intake, monthly promotion, quarterly re-balance keep eval sets honest]]
