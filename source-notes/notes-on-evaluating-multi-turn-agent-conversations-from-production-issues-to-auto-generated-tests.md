---
type: "source-note"
title: "Notes on: Evaluating multi-turn agent conversations: From production issues to auto-generated tests"
raw: "evaluating-multi-turn-agent-conversations-from-production-issues-to-auto-generated-tests"
url: "https://latitude.so/blog/evaluating-multi-turn-agent-conversations"
created_at: "2026-12-11T09:02:27Z"
updated_at: "2026-12-11T09:02:27Z"
---

# Notes on: Evaluating multi-turn agent conversations: From production issues to auto-generated tests

- Source: [[evaluating-multi-turn-agent-conversations-from-production-issues-to-auto-generated-tests]]
- Link: <https://latitude.so/blog/evaluating-multi-turn-agent-conversations>

## What it says

Latitude argues that multi-turn agent evaluation is categorically different from single-turn LLM evaluation because errors compound across turns: an early misparse corrupts later context and yields a confidently wrong final answer. The article maps production trajectory evaluation onto a closed loop (Observe, Cluster, Annotate, Generate, Test), a set of trajectory-level metrics, and simulation strategies that stress adversarial paths and non-deterministic execution.

## Claims drawn from this source

- **Final-output-only evaluation passes 20-40% more test cases than full trajectory evaluation reveals.** According to Wei et al., 2023, agents evaluated only on final-output quality pass 20-40% more test cases than full trajectory evaluation reveals.
- **Errors compound silently across turns.** A misunderstanding at turn 2 can corrupt the context, produce a bad tool call at turn 4, and yield a confidently incorrect final answer at turn 8, with no individual step flagging an error.
- **Synthetic benchmarks do not represent production conversations.** Production conversations include ambiguous follow-ups, contradicted inputs, mid-conversation constraint changes, and phrasing that stress-tests parsing in ways no benchmark constructor anticipated.
- **Trajectory evaluation requires production traces.** Evaluating context maintenance across 12 turns requires the full conversation trace: intermediate tool calls, internal reasoning steps, and state at each turn. Input-output-pair frameworks cannot capture this.
- **Tool use and state management are invisible to standard evals.** Standard frameworks score response quality, not whether a tool was called with correct arguments, whether tool responses were incorporated into the next step, or whether state was preserved across turns.
- **Production failures become eval cases through a five-step loop.** Observe multi-turn traces in production with full span capture, cluster related failures into a prioritized issue list, have domain experts annotate failing traces, auto-generate eval cases from the annotations (GEPA), then run the suite as a CI/CD gate on deployment candidates and sampled live sessions.
- **Trajectory-level metrics go beyond final answer.** The article names goal completion rate, conversation coherence, tool use correctness, recovery from misunderstandings, and step efficiency as the metrics that catch multi-turn failures.
- **20+ simulation passes per scenario provide statistical coverage of non-deterministic paths.** A passing-once scenario that fails 3 out of 10 runs is failing intermittently; running the same starting scenario 20+ times across the distribution of execution paths catches this.
