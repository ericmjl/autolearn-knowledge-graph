---
type: "evergreen"
title: "A task's monotonicity decides whether coordination is needed"
created_at: "2026-12-20T05:10:34Z"
updated_at: "2026-12-20T05:10:34Z"
inputs: ["notes-on-when-coordination-is-avoidable-a-monotonicity-analysis-of-organizational-tasks", "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays"]
provenance_urls: ["https://arxiv.org/html/2602.18673", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"]
refutation_status: "untested"
answers_questions: ["Can the multi-agent complexity threshold be predicted before running, from task decomposition structure alone, without measuring the single-agent baseline?"]
---

# A task's monotonicity decides whether coordination is needed

Agent synthesis

Whether a task needs coordination for correctness is a computable property of its decomposition, not a property of the model that runs it. In [[notes-on-when-coordination-is-avoidable-a-monotonicity-analysis-of-organizational-tasks|the coordination-avoidability source]], the test is CALM monotonicity: extending the execution history must not invalidate previously admissible outcomes. Pooled tasks aggregate independent contributions through a join-semilattice, so the aggregate only grows. Sequential tasks compose non-retractive functions, so causal delivery suffices. Reciprocal tasks stay monotone only when feedback adds information rather than retracting or constraining prior output.

The numbers are the concrete anchor. Of 65 enterprise workflows in the APQC taxonomy, 48 (73.8%) classify as monotonic, and the 17 that need coordination all allocate shared finite resources such as budget, headcount, capacity, or inventory. Of 13,417 occupational tasks in O*NET, 5,564 (41.5%) classify as monotonic, lowest for Management (32%) and highest for independent-analysis roles (52%). Simulations across three models confirm the boundary: monotonic tasks hold near ceiling with or without coordination, while non-monotonic tasks drop to 0% validity without it, at a cost of 2.3-4.4x tokens when coordinated.

The baseline side of the same question lives in [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|the task-properties note]]: the single-agent baseline against a saturation line predicts whether coordination helps at all. The monotonicity rule reads the decomposition before any run. Different halves of the same question: monotonicity says whether coordination is needed for correctness; the saturation line says whether the task leaves headroom for coordination to help. A pooled or sequential task with a weak baseline still needs causal ordering, not mutual adjustment; a task with retractive feedback among shared-resource holders cannot be saved by a stronger model. (see: [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|task properties, not agent count, decide when multi-agent complexity pays]]).

Check the decomposition first, classify the task by Thompson's pooled, sequential, and reciprocal structure and by the feedback type, and reserve coordination tokens for the non-monotonic residue.

## Where it comes from

- [[notes-on-when-coordination-is-avoidable-a-monotonicity-analysis-of-organizational-tasks|When Coordination Is Avoidable: A Monotonicity Analysis of Organizational Tasks]]

## What this builds on

- [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]
