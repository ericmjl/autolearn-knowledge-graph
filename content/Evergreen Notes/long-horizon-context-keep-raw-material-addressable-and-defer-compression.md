---
type: "evergreen"
title: "Long-horizon context: keep raw material addressable and defer compression"
created_at: "2026-12-03T03:04:37Z"
updated_at: "2026-12-03T03:04:37Z"
inputs: ["notes-on-stop-summarizing-your-context-start-querying-it", "context-signals-outrank-context-size"]
provenance_urls: ["https://abnershang.com/blog/prime-intellect-rlm", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does minimal-prompt Goldilocks discipline hold for long-horizon multi-step agents, or does step count change the optimal context size?"]
links: [{"to": "context-signals-outrank-context-size", "rel": "extends", "why": "A builds on B’s just-in-time/signal-selection idea by adding the timing of compression and the need to keep raw material queryable rather than replaced by summaries."}]
created: "2026-12-03T03:04:37Z"
date: "2026-12-03"
---
Agent synthesis

Long-horizon agents should keep raw context addressable and defer compression until a question exists, because step count turns upfront summaries into lossy guesses about what later steps will need. A one-shot agent wins from a minimal prompt: context signals outrank context size, and the leverage comes from which tokens you select, not how many you fit. An agent that runs for hours or days accumulates turns far faster than it can predict which details matter later, and a summary written at turn 40 asks the model to guess what turns 41 through 400 will need.

The new source makes that failure concrete. Summaries are useful as maps, but they become brittle when they replace the raw material: a coding agent compresses a file into a broad description and later misses a rate-limit branch; a research agent turns sources into themes and loses which source supported which claim; a multi-day agent keeps a running decision log with only chosen decisions and reopens questions it had settled. The Recursive Language Models framing attacks the problem at the timing of compression: the model writes Python scripts to grep a log, count matches, or extract rows, and spawns sub-LLMs that read a large body and return a narrow answer, so compression happens when a concrete question exists instead of before one does.

The evidence joins two notes. The context-signals note says to carry lightweight identifiers and pull data just-in-time with metadata as the cue, and that sub-agents with 1,000-2,000-token summaries keep working memory clean for long-horizon work. The new source shows the blind spot in that pattern: a summary that replaces the territory instead of mapping it silently drops provenance and rejected alternatives. Querying fixes it in a specific way, since a zero-match grep result is itself information and a large source stays available for later questions, but it is not free: latency and tool-call overhead are paid repeatedly instead of once, and the raw material must remain reachable or the agent is reduced to guessing.

Concretely, keep the raw artifacts on disk or in an indexed store, give the agent scripts and sub-LLMs to query them on demand, and use summaries as maps rather than as the only remaining copy of the territory (see: context signals outrank context size). Deploy upfront summarization only when the horizon is short and the task shape is stable; for long-horizon work, the optimal context size is governed by what the next question needs, not by what fits in the window.

## Where it comes from

- [[notes-on-stop-summarizing-your-context-start-querying-it|Stop Summarizing Your Context. Start Querying It.]]

## What this builds on

- [[context-signals-outrank-context-size|Context signals outrank context size]]

## How it relates

- Extends [[context-signals-outrank-context-size|Context signals outrank context size]]: A builds on B’s just-in-time/signal-selection idea by adding the timing of compression and the need to keep raw material queryable rather than replaced by summaries.

## Entities mentioned

- [[Entities/Concept/defer-compression|defer compression]] (Concept)
- [[Entities/Concept/just-in-time|just-in-time]] (Concept)
- [[Entities/Concept/metadata|metadata]] (Concept)
- [[Entities/Concept/raw-material|raw material]] (Concept)
- [[Entities/Concept/sub-agents|sub-agents]] (Concept)
- [[Entities/Concept/summaries|summaries]] (Concept)
- [[Entities/Concept/upfront-summarization|upfront summarization]] (Concept)
- [[Entities/Method/python-scripts|Python scripts]] (Method)
- [[Entities/Method/querying|Querying]] (Method)
- [[Entities/Method/recursive-language-models|Recursive Language Models]] (Method)
- [[Entities/Tool/grep|grep]] (Tool)
- [[Entities/Tool/indexed-store|indexed store]] (Tool)
