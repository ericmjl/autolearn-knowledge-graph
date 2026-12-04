---
type: "evergreen"
title: "Decay is per page type, and access resets the clock"
created_at: "2026-12-04T10:01:51Z"
updated_at: "2026-12-04T10:01:51Z"
inputs: ["notes-on-github-bradduy-wiki-knowledge-compiler-wiki-knowledge-compiler-turn-your-documents-into-a", "a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise"]
provenance_urls: ["https://github.com/bradduy/wiki-knowledge-compiler", "https://rohitghumare.com/blog/llm-wiki-v2/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["How should retention decay constants be set per fact type in a compiled wiki, and how does confirmation against a new source interact with decay?"]
links: [{"to": "a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise", "rel": "extends", "why": "Note A builds on Note B’s lifecycle/decay idea by adding concrete per-page-type half-lives and the access/reinforcement reset mechanism."}]
created: "2026-12-04T10:01:51Z"
date: "2026-12-04"
---
Agent synthesis

Retention decay works when the half-life is set per page type and access or reinforcement resets the clock. The wiki-knowledge-compiler plugin numbers this directly: concepts at 180 days, insights at 60 days, drafts at 30 days, with decay applied by /wiki-update and reset by access or reinforcement. A wiki that holds every page as equally true fails the same way: no clock, no decay.

The sampled evergreen argues the lifecycle is non-negotiable and names the missing layers: confidence, supersession, decay, consolidation tiers, typed graph, hybrid search. The plugin supplies the two knobs that make decay real: per-type half-lives, sized to how durable each claim type is, and a reset trigger, access or reinforcement, that keeps confirmed pages alive while unvisited drafts fade. The synthesis is that decay is not punishment; it is a freshness sort key, and access is the one signal that separates a page worth keeping from a page decayed into noise.

This connects with the confidence note: a page's score says how many sources support it, but only a clock and a reset say how long that support still holds. A confirmation against a new source should reset the curve and lift the verified date, not just staple a citation onto the page (see: compiled wiki trades per-query retrieval for persistent knowledge).

Set half-lives by page type, wire access and reinforcement as resets, and review decayed pages instead of deleting them, since a draft at 30 days and a concept at 180 days decay on different clocks.

## Where it comes from

- [[notes-on-github-bradduy-wiki-knowledge-compiler-wiki-knowledge-compiler-turn-your-documents-into-a|GitHub - bradduy/wiki-knowledge-compiler: Wiki Knowledge Compiler: Turn your documents into a personal LLM knowledge base]]

## What this builds on

- [[a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|A compiled wiki needs a lifecycle or it fills with plausible noise]]

## How it relates

- Extends [[a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|A compiled wiki needs a lifecycle or it fills with plausible noise]]: Note A builds on Note B’s lifecycle/decay idea by adding concrete per-page-type half-lives and the access/reinforcement reset mechanism.

## Entities mentioned

- [[Entities/Concept/access-or-reinforcement|access or reinforcement]] (Concept)
- [[Entities/Concept/confidence|confidence]] (Concept)
- [[Entities/Concept/freshness-sort-key|freshness sort key]] (Concept)
- [[Entities/Concept/half-life|half-life]] (Concept)
- [[Entities/Concept/retention-decay|retention decay]] (Concept)
- [[Entities/Tool/wiki-update|/wiki-update]] (Tool)
- [[Entities/Tool/wiki-knowledge-compiler|wiki-knowledge-compiler]] (Tool)
