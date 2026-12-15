---
type: "source-note"
title: "Notes on: Agentic RAG: Retrieval as a Tool Call (2026)"
raw: "agentic-rag-retrieval-as-a-tool-call-2026"
url: "https://khimananda.com/blog/agentic-rag-retrieval-as-a-tool-call-not-a-pipeline-step"
created_at: "2026-12-15T04:02:15Z"
updated_at: "2026-12-15T04:02:15Z"
---

# Notes on: Agentic RAG: Retrieval as a Tool Call (2026)

- Source: [[agentic-rag-retrieval-as-a-tool-call-2026]]
- Link: <https://khimananda.com/blog/agentic-rag-retrieval-as-a-tool-call-not-a-pipeline-step>

## What it says

The article argues that classic single-pass RAG fails questions whose second search is only constructible after seeing the first result, and that an agentic loop that re-queries with evidence-informed refinements can close that gap. It says the loop must be capped in code, not only in the prompt, and that routing and hop-level evaluation decide whether the extra hops earn their cost.

## Claims drawn from this source

- **Retrieval as a tool call, not a pipeline step.** Registering the retriever as a tool lets the model decide whether, when, and how many times to call it, the same way it decides to call a calculator or a web search function.
- **Some questions are unanswerable in one pass.** A combined question like which engineer worked on both the migration and the incident lives across documents and requires the second query to be built from the first result, which a static query embedding cannot do.
- **Caps must live in code, not only in the prompt.** A hard hop limit, a hard limit on total evidence gathered, a duplicate-query check, and a no-progress check (a hop surfacing the same chunks as before) all force the loop to stop; a system prompt asking for at most three retrievals is a suggestion the model can ignore.
- **Route by query shape.** Simple queries go straight to single-pass retrieval; only cross-referencing questions go to the agentic path, same decision problem as model routing applied to architecture.
- **Evaluate at the hop level.** Log the hop count, each hop's query, and whether each hop introduced evidence the previous one lacked; the hop-level recall@k and precision@k metrics apply on hop three as on hop one.
- **Cost scales with hop count.** A two-hop answer costs roughly twice a single-pass answer in retrieval calls and generation tokens; a four-hop answer roughly four times, plus latency of sequential round trips, and OpenTelemetry's gen_ai.execute_tool.duration is the natural place to track it.
