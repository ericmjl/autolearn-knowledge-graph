---
type: "evergreen"
title: "Focused agents outperform tool-heavy monoliths"
created_at: "2026-11-21T03:02:24Z"
updated_at: "2026-11-21T03:02:24Z"
inputs: ["notes-on-langgraph-multi-agent-workflows-langchain", "notes-on-multi-agent-system-wikipedia"]
provenance_urls: ["https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
created: "2026-11-21T03:02:24Z"
date: "2026-11-21"
---
Agent synthesis

Splitting tools and responsibilities across focused agents with separate prompts outperforms one agent selecting from dozens of tools. The mechanism is decomposition: each agent gets its own prompt, LLM, tools, and custom code, with agents represented as nodes in a graph whose edges manage control flow and shared state, so each agent can be evaluated and improved independently without breaking the larger application.

The LangGraph: Multi-Agent Workflows (LangChain) source states directly that grouping tools and responsibilities with separate prompts—including their own instructions, few-shot examples, or fine-tuned LLMs—can give better results than a single agent selecting from dozens of tools, and that multi-agent designs enable individual evaluation and improvement of each agent. The Multi-agent system (Wikipedia) source reinforces the boundary: multi-agent systems can solve problems that are difficult or impossible for an individual agent or a monolithic system, with LLM-based MAS extending this through more sophisticated interaction and coordination.

Together, the two sources show that focused decomposition is not merely an organizational preference but a capability gain: a monolithic agent is constrained by its tool selection and single prompt, while a graph of focused agents gains specialized instructions, independent evaluation, and the ability to tackle problems beyond single-agent reach. This full case is not made by either source alone: the mechanism and the direct claim come from the LangGraph source, while the broader rationale and the caveat that unstructured LLM interaction introduces emergent dialects, protocol drift, and observability gaps come from the Wikipedia source, so the benefit of focused agents depends on deliberate graph structure rather than open-ended swarming.

## Where it comes from

- [[notes-on-langgraph-multi-agent-workflows-langchain|LangGraph: Multi-Agent Workflows (LangChain)]]
- [[notes-on-multi-agent-system-wikipedia|Multi-agent system (Wikipedia)]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[focused-agents-hold-together-through-artifacts-not-prose|Focused agents hold together through artifacts, not prose]]: Note A builds on Note B’s focused-agents claim and adds a new condition/mechanism: decomposition gains depend on artifact-based handoffs rather than prose.
- Extended by [[focused-multi-agent-graphs-still-drift-so-stability-needs-instrumentation|Focused multi-agent graphs still drift, so stability needs instrumentation]]: Note A builds on Note B’s focused-agent/graph-structure claim by adding drift instrumentation and always-on oversight as the stability mechanism.
- Extended by [[full-execution-traces-make-multi-agent-failure-attribution-work|Full execution traces make multi-agent failure attribution work]]: Note A builds on Note B's focused-agent decomposition claim and adds the new condition/mechanism that full step-level traces and attribution are required for the decomposition to pay off.
- Extended by [[specialized-agents-fail-through-coordination-not-capability|Specialized agents fail through coordination, not capability]]: Note A builds on Note B's focused-agent decomposition claim and adds the coordination-failure mechanism, conditions, and scope.

## Entities mentioned

- [[Entities/Concept/decomposition|decomposition]] (Concept)
- [[Entities/Concept/deliberate-graph-structure|Deliberate graph structure]] (Concept)
- [[Entities/Concept/focused-agents|Focused agents]] (Concept)
- [[Entities/Concept/llm-based-mas|LLM-based MAS]] (Concept)
- [[Entities/Concept/monolithic-agent|Monolithic agent]] (Concept)
- [[Entities/Concept/multi-agent-systems|multi-agent systems]] (Concept)
- [[Entities/Concept/open-ended-swarming|Open-ended swarming]] (Concept)
