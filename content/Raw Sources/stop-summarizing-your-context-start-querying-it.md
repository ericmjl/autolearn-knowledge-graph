---
title: "Stop Summarizing Your Context. Start Querying It."
type: "raw-source"
url: "https://abnershang.com/blog/prime-intellect-rlm"
author: "Abner Shang"
publication: "Abner Shang"
published: "2026-05-29"
archived: "2026-12-03T03:02:25Z"
created: "2026-12-03T03:02:25Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Abner Shang  
> **Title:** Stop Summarizing Your Context. Start Querying It.  
> **Published in:** Abner Shang  
> **Date:** 2026-05-29  
> **Original:** <https://abnershang.com/blog/prime-intellect-rlm>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-stop-summarizing-your-context-start-querying-it|Source note]]
Themes: [[Context, memory and tools]]
Why it was archived: Does minimal-prompt Goldilocks discipline hold for long-horizon multi-step agents, or does step count change the optimal context size?

## Archived text

The default fix for an agent that forgets is to make its context window bigger. The second default fix is to summarize old turns so they take up less room. Prime Intellect's framing of Recursive Language Models, or RLMs, points at a problem with that second fix: it compresses information before the model knows which details will matter later.

Summarization is lossy compression performed in advance. It asks a model at turn 40 to guess what turns 41 through 400 will need. Sometimes that is fine. On longer tasks, the guess becomes riskier. An identifier, rejected alternative, constraint, exception, source citation, or edge case can look unimportant when the summary is written and become important much later.

The RLM framing changes the relationship between model and context. Context is not just a buffer the model passively shrinks. It becomes a resource the model can operate on. Instead of compressing the whole past into a shorter substitute, the model can delegate work to Python scripts and sub-LLMs that fetch, filter, or recompute the relevant slice when a concrete question exists.

Why upfront summaries are brittle

A summary made early is a prediction about future relevance. The longer the task runs, the more that prediction is tested.

Summaries are useful as navigation aids. The risk appears when a summary replaces the raw material. At that point, omitted information may no longer be recoverable. The agent may notice confusion, fill the gap with a guess, or proceed as if the missing detail was never there.

A few plausible failure modes:

- A coding agent compresses a file into a broad description such as "handles auth and logging," then later misses a rate-limit branch that was not included in the summary.
- A research agent turns a set of sources into themes, then cannot recover which specific source supported a specific claim because the provenance was dropped.
- A multi-day task agent keeps a running decision summary, but records only the chosen decisions and not the rejected alternatives, so it later reopens questions that had already been settled.

These examples are not reported benchmark results from the source. They are the kinds of failure that follow from replacing addressable context with an early lossy representation.

What active context management changes

Prime Intellect names two mechanisms in the RLM setup:

- Python scripts: instead of reading and remembering a large artifact, the model writes code to query it. It can grep a log, count matches, extract rows that satisfy a predicate, or inspect a file section. The artifact stays available; the model pulls what the current step requires.
- Sub-LLMs: instead of stuffing a large body of text into the main context, the model can spawn a focused sub-call to read it and return a narrow answer. The main model receives a result, while the larger source remains available for later questions.

The difference is timing. A conventional summary compresses before the question is known. Delegation delays compression until there is a specific question. The model is still filtering, but it is filtering against a real need rather than an anticipated one.

This also changes some failure signals. If a script searches for an error string and returns zero matches, that result is itself information. If an early summary omitted the same error string, the main model may not know whether the error was absent, ignored, or compressed away. Querying does not guarantee correctness, but it can make the retrieval step more inspectable.

The tradeoff

This is not free. Delegation adds latency and tool-call overhead. A summary is paid once up front; querying is paid repeatedly. Active context management also assumes the raw material remains reachable, whether on disk, in a database, in logs, or in some other store the model can access. If the original artifact was discarded, there is nothing left to query.

The retrieval step can fail too. A model can write the wrong grep, ask a sub-LLM the wrong question, over-trust a narrow result, or miss evidence because the artifact is poorly indexed. Active management moves the main failure point from premature compression to retrieval quality. It does not remove the need for careful system design.

The narrower claim is enough: for long-horizon agents, it is often safer to keep raw context addressable and defer compression until a question exists. That avoids permanently trading away information before its value is known. The source describes this as part of a 2026 paradigm for long-horizon agents. Given the limited detail available, that should be read as a directional framing rather than a proven empirical result.

What to take from this

If you are building an agent that runs for hours or days, look for the places where summaries replace source material. Those are the points where the system is predicting what future steps will not need.

Where possible, keep the raw artifact and give the model a way to query it. Use summaries as maps, not as the only remaining copy of the territory. Treat context less like something the agent must carry forever, and more like something it can return to when the next question becomes clear.
