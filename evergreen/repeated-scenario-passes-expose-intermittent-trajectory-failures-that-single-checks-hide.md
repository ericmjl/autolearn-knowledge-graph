---
type: "evergreen"
title: "Repeated scenario passes expose intermittent trajectory failures that single checks hide"
created_at: "2026-12-11T09:09:38Z"
updated_at: "2026-12-11T09:09:38Z"
inputs: ["notes-on-evaluating-multi-turn-agent-conversations-from-production-issues-to-auto-generated-tests", "trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs"]
provenance_urls: ["https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does production trajectory-level evaluation actually look like: which metrics, which tools, and what do teams do with anomalous traces?"]
---

# Repeated scenario passes expose intermittent trajectory failures that single checks hide

Agent synthesis

Repeated scenario passes expose intermittent agent failures that a single pass hides. A multi-turn run that passes once and fails three of ten attempts is failing intermittently, not rarely. In [[notes-on-evaluating-multi-turn-agent-conversations-from-production-issues-to-auto-generated-tests|the Latitude source]], a 10-step agent with 3 conditional branches has 2^3 = 8 possible execution paths, and running the same starting scenario 20 or more times, scoring across the distribution of paths taken, is the fix.

The compounding error shape explains why this has to happen before deployment. A turn 2 misunderstanding can corrupt the state, a bad tool call at turn 4, and a confidently wrong answer at turn 8, and no individual step flags the error. [[trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs|the trace-level evaluation note]] makes the same point from the step side: the last turn can look right while the steps behind it were broken.

The metric layer that makes intermittent failure legible comes from the same source. Goal completion rate asks whether the agent accomplished the user's original intent by the end; conversation coherence asks whether it held constraints and understanding across turns; tool-use correctness asks whether arguments, including data passed forward from prior turns, were constructed correctly; recovery asks whether the agent updated when the user clarified; step efficiency asks whether the actual path matched the optimal one or spun into loops. Simulation is the pre-deployment layer of this work: a synthetic LLM user follows a persona and a goal, responds dynamically, and forces the agent through adversarial paths, including contradictions, mid-conversation constraint changes, and tool failure modes.

The loop behind the metrics is the same one the wiki already describes: production failures cluster, annotate, generate eval cases, and gate deployment, and each confirmed failure becomes a test case that makes the same regression less likely to resurface. Run the same scenario 20 or more times before shipping, and treat any intermittent pass as an open defect, not a lucky win.

## Where it comes from

- [[notes-on-evaluating-multi-turn-agent-conversations-from-production-issues-to-auto-generated-tests|Evaluating multi-turn agent conversations: From production issues to auto-generated tests]]

## What this builds on

- [[trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs|Trace-level evaluation is the only check that catches lucky-correct agent runs]]
