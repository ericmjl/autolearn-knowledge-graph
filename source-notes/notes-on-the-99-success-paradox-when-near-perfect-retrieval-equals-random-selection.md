---
type: "source-note"
title: "Notes on: The 99% Success Paradox: When Near-Perfect Retrieval Equals Random Selection"
raw: "the-99-success-paradox-when-near-perfect-retrieval-equals-random-selection"
url: "https://iclr-blogposts.github.io/2026/blog/2026/bits-over-random/"
created_at: "2026-12-12T14:04:08Z"
updated_at: "2026-12-12T14:04:08Z"
---

# Notes on: The 99% Success Paradox: When Near-Perfect Retrieval Equals Random Selection

- Source: [[the-99-success-paradox-when-near-perfect-retrieval-equals-random-selection]]
- Link: <https://iclr-blogposts.github.io/2026/blog/2026/bits-over-random/>

## What it says

Bits-over-Random measures retrieval selectivity against a random-chance baseline instead of raw hit rates. Doubling the retrieval depth without a matching gain in success costs about a bit of selectivity, and the math collapses when relevance is abundant relative to corpus size. The same collapse hits LLM agent tool selection: dumping every tool definition into context pushes lambda past the danger zone, so even a perfect tool selector is guessing.

## Claims drawn from this source

- **BoR measures how much better than random chance a retrieval bundle is.** BoR equals log2 of the observed success rate over the random-chance success rate at the same K. Each bit represents one doubling of effectiveness over random selection.
- **Doubling K costs about a bit of selectivity once success plateaus.** When retrieval depth doubles but the success rate does not, about one bit of selectivity is lost; at higher success rates, doubling K keeps selectivity impossible because observed success cannot double past 1.0.
- **Near-perfect Success@K can hide random-level performance.** On 20 Newsgroups, raising K from 10 to 100 lifted Success@K to 100% while a modern instruction-tuned LLM's accuracy dropped from 66% to 50% and token cost rose 10x.
- **Retriever improvements yield diminishing returns at large K.** On MS MARCO with 41 systems, recall@1000 ranges from 85.7% (BM25) to 98.7% (SimLM), yet all 41 systems cluster within 0.2 bits of the theoretical BoR ceiling at K=1000.
- **The collapse boundary is lambda = K times average relevant items divided by corpus size.** When lambda reaches 3 to 5, random selection already succeeds most of the time, the ceiling for any system approaches zero, and selectivity becomes mathematically impossible regardless of model quality.
- **Dumping all tool definitions into context collapses tool selection to chance.** In Anthropic's 58-tool example with 3 to 5 relevant tools, showing all 58 tools puts lambda near 4 and caps a perfect selector at roughly 0.02 bits of selectivity over random; Anthropic reports the most common failures are wrong tool selection and incorrect parameters, especially with similar tool names.
- **Small corpora hit the collapse boundary fastest.** With small N, tool-based agents reach the collapse zone quickly; the post notes agentic systems struggle with tool selection far more than RAG systems struggle with document retrieval, and calls for aggressive filtering: two-stage retrieval, dynamic tool loading, and clustering by function domain.
- **Tool definitions can consume tens of thousands of tokens before an agent reads the request.** Anthropic reports tool definitions can consume 50,000+ tokens, with example setups at 55K tokens for 58 tools, 100K+ with integrations like Jira, and 134K tokens before optimization; the 2025 guidance is to discover and load tools on-demand.
