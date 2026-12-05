---
title: "retry loops"
---

Retry loops are repeated retry attempts that retry budgets replace by capping attempts and stopping by escalating or failing rather than retrying into infinity.

**Type:** Concept  
**Also called:** retry loop  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "Retry budgets replace retry loops."
- [[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]] — "and a simple retry loop scored 92.0% at $2.51"

## Relations

- evaluated on [[Entities/Dataset/humaneval|HumanEval]] — "On the HumanEval coding benchmark, LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93 and a simple retry loop scored 92.0% at $2.51." ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- contrasts with [[Entities/Tool/gpt-4|GPT-4]] — "calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93 and a simple retry loop scored 92.0% at $2.51" ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- contrasts with [[Entities/Method/lats|LATS]] — "LATS (tree-search) scored 88.0% at a total cost of $134.50 per run, while calling GPT-4 directly with no agent scaffolding scored 89.6% at $1.93 and a simple retry loop scored 92.0% at $2.51." ([[Source Notes/notes-on-why-ai-agent-benchmarks-ignore-cost-and-why-it-matters|Notes on: Why AI Agent Benchmarks Ignore Cost (And Why It Matters)]])
- contrasts with [[Entities/Concept/retry-budget|retry budget]] — "Retry budgets replace retry loops." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
