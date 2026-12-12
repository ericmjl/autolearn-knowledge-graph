---
type: "evergreen"
title: "Catalog pruning is necessary, but retrieval must also fail loud"
created_at: "2026-12-12T09:16:54Z"
updated_at: "2026-12-12T09:16:54Z"
inputs: ["notes-on-where-just-in-time-context-retrieval-silently-breaks-john-young", "merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish"]
provenance_urls: ["https://jyoung.dev/blog/jit-context-retrieval-failure/", "https://arxiv.org/html/2510.20036", "https://agentengineering.org/articles/designing-tools-for-agents/", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["When tools are merged and filtered to top-k, how should the retriever treat rare but legitimate tool uses, and does the merged tool preserve distinctions the agent needs?"]
---

# Catalog pruning is necessary, but retrieval must also fail loud

Agent synthesis

Filtering a noisy tool catalog to top-k lifts selection accuracy, but it cannot make the agent trust what it reads: every runtime resolution stays open to a failure the agent will not see. The fix has two halves. The catalog half comes from [[merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish|the versioned catalog note]]; the failure half comes from [[notes-on-where-just-in-time-context-retrieval-silently-breaks-john-young|the JIT-retrieval source]].

The broken pointer returns an empty string that reads to the model like a successful fetch, so the agent fills the gap from memory and the answer looks confident. In [[notes-on-where-just-in-time-context-retrieval-silently-breaks-john-young|the JIT-retrieval source]], the rot of an hour-old token is the sharpest version of the same failure. A one-line tool description is the routing surface, so an overlapping pair selects the wrong tool with no ambiguity surfaced; a semantic search that returns the nearest neighbor on a question with no answer reads as a ranked fact; an uncapped loop keeps retrieving until the budget is spent.

The catalog half is concrete. In [[merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish|the merging note]], an automated merger consolidates overlapping tools (82-95% call-level coverage, 80-96% capability coverage, 95.4% correct merge decisions) and a hybrid sparse-plus-dense retriever cuts average context length from 32,563 to 469 tokens on BFCL (98.6%) while lifting selection accuracy 8.8% to 38.6%. The failure-side numbers sit in [[notes-on-where-just-in-time-context-retrieval-silently-breaks-john-young|the same source]]: 97.1% of MCP descriptions carry at least one quality issue, 107 tools made both large and small models fail completely while 10 tools performed perfectly, and refusal rate rose from 0.767 to 0.828 once retrieval could report absence.

Put the two halves together and the prescription is concrete. Keep the long tail reachable behind a search tool rather than dropping rare tools entirely, polish the survivors, and cap the loop at three passes with a legible absence signal. Surface a loud error on a dead or empty resolution, abstain rather than re-inject a raw payload, and treat the failure contract as the part of the pipeline the loop can trust.

## Where it comes from

- [[notes-on-where-just-in-time-context-retrieval-silently-breaks-john-young|Where Just-in-Time Context Retrieval Silently Breaks — John Young]]

## What this builds on

- [[merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish|Merging overlapping tools and filtering to top-k beats description polish]]
