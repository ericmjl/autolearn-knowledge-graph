---
type: "evergreen"
title: "Tool selection is a selectivity problem, not a coverage problem"
created_at: "2026-12-12T14:13:00Z"
updated_at: "2026-12-12T14:13:00Z"
inputs: ["notes-on-the-99-success-paradox-when-near-perfect-retrieval-equals-random-selection", "tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand"]
provenance_urls: ["https://iclr-blogposts.github.io/2026/blog/2026/bits-over-random/", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do agents select the right tool among hundreds of names and descriptions, and what happens when the discovery layer picks wrong?"]
---

# Tool selection is a selectivity problem, not a coverage problem

Agent synthesis

Tool selection is a selectivity problem, not a coverage problem. A model that sees every tool in the catalog scores 100% coverage while delivering near-zero chance-corrected signal, because the collapse boundary depends on how many tools are shown against how many are relevant.

The mechanism is a ratio, lambda: the number of items on display times the average number of relevant items per task, divided by the pool size. In [[notes-on-the-99-success-paradox-when-near-perfect-retrieval-equals-random-selection|the selectivity source]], lambda of 3 to 5 marks the collapse zone, where random selection already wins and even a perfect selector approaches 0 bits of selectivity. Applied to the 58-tool example with 3 to 5 relevant tools, showing all tools puts lambda near 4, capping a perfect selector at roughly 0.02 bits over chance. In the document-retrieval case, raising K from 10 to 100 lifted Success@K on 20 Newsgroups to 100% while accuracy fell from 66% to 50% and token cost rose 10x.

In [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|the tool-retrieval note]], names and descriptions stay visible while schemas load on demand, keeping the cached prefix intact and unneeded schemas out of the bill. That solves the token problem but not the guessing. Names and descriptions are the selection surface, and once every tool rests on that surface the visible pool stops identifying the right tool. Smallest viable pool: filter before visibility, not just after the choice.

The durable rule: match the candidate pool to the selectivity ceiling, not to the catalog size. Show the top handful of tools that fit the task, keep schemas deferred, and think in terms of the visible candidate count, since lambda tracks exactly that number.

## Where it comes from

- [[notes-on-the-99-success-paradox-when-near-perfect-retrieval-equals-random-selection|The 99% Success Paradox: When Near-Perfect Retrieval Equals Random Selection]]

## What this builds on

- [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|Tool retrieval keeps names and descriptions visible while schemas load on demand]]
