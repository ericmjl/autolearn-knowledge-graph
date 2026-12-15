---
type: "evergreen"
title: "Code-side caps bind the stop condition for retrieval loops"
created_at: "2026-12-15T04:11:48Z"
updated_at: "2026-12-15T04:11:48Z"
inputs: ["notes-on-agentic-rag-retrieval-as-a-tool-call-2026", "sufficiency-gates-bound-multi-hop-retrieval-loops", "adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination"]
provenance_urls: ["https://khimananda.com/blog/agentic-rag-retrieval-as-a-tool-call-not-a-pipeline-step", "https://dev.to/shakti_mishra_308e9f36b5d/standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision-2e1d", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://arxiv.org/html/2503.03586", "https://arxiv.org/abs/2210.03629", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How should an interleaved retrieval agent decide when to stop pulling evidence for a discriminating task?"]
---

# Code-side caps bind the stop condition for retrieval loops

Agent synthesis

An interleaved retrieval loop stops because of code-side caps, not because a prompt asks it to stop, and the fourth check that matters is the no-progress one: a hop that returns the same chunks the previous hop already surfaced means the loop is burning tokens without moving the answer.

In [[notes-on-agentic-rag-retrieval-as-a-tool-call-2026|the new source]], the retriever registers as a tool the model can call multiple times, and the loop closes when a query becomes only askable after the first result lands. Four caps turn an open-ended "call this tool as many times as you need" into a bounded loop: a hard limit on hops, a hard limit on total evidence gathered, a duplicate-query check that treats a repeated search as a stop signal, and a no-progress check that stops the loop when a new retrieval surfaces the same three chunks the previous hop already surfaced. A system prompt saying "retrieve at most three times" is a suggestion the model can ignore under pressure. A for loop with a fixed range cannot be ignored.

In [[sufficiency-gates-bound-multi-hop-retrieval-loops|the sufficiency-gate evergreen]], the gate is the loop's termination condition: the planner asks whether the context in hand is enough before every hop, and an unbounded loop against a live index is a denial-of-service vector. The two layers compose. The gate asks the semantic question of whether the evidence is enough; the code caps make the answer binding. MAX_HOPS and the token budget bound the loop's shape, while the duplicate-query and no-progress checks bound its content, the part a token budget cannot see. A gate that fires every hop on a semantically marginal answer still lets the loop cycle through the same chunks; the no-progress check catches exactly that.

The cost side comes from both layers. In [[notes-on-agentic-rag-retrieval-as-a-tool-call-2026|the new source]], each hop costs roughly one extra round trip plus the tokens spent reasoning between hops, doubling cost at two hops and quadrupling it at four, and hop-count logging with hop-level contribution is the way to tell whether the caps are too tight, too loose, or about right; a correct answer in four unnecessary hops scores the same as one in two. In [[sufficiency-gates-bound-multi-hop-retrieval-loops|the sufficiency-gate evergreen]], the same discipline pairs with routing, a cheap classifier sending simple lookups to single-hop retrieval and reserving the loop for questions that decompose. [[adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Static CoT stays competitive on flat, isolated-function tasks]], where the context is already in the prompt; the loop earns its cost on context-dependent discrimination, where hop one's results build the second query.

Start with a code-side cap in the loop you ship, keep the semantic gate at the boundary, route easy questions past the loop, and log per-hop queries and whether each hop introduced evidence the earlier hops lacked.

## Where it comes from

- [[notes-on-agentic-rag-retrieval-as-a-tool-call-2026|Agentic RAG: Retrieval as a Tool Call (2026)]]

## What this builds on

- [[sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]]
- [[adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]]
