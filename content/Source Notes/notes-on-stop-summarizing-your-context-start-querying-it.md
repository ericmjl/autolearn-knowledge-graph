---
type: "source-note"
title: "Notes on: Stop Summarizing Your Context. Start Querying It."
raw: "stop-summarizing-your-context-start-querying-it"
url: "https://abnershang.com/blog/prime-intellect-rlm"
created_at: "2026-12-03T03:03:04Z"
updated_at: "2026-12-03T03:03:04Z"
created: "2026-12-03T03:03:04Z"
date: "2026-12-03"
---
- Archived full text: [[stop-summarizing-your-context-start-querying-it|Full archived text, with credits]]
- Link: <https://abnershang.com/blog/prime-intellect-rlm>

## What it says

According to the source, the default fixes for an agent that forgets (bigger context windows, summarizing old turns) miss the problem. Summarization is lossy compression performed in advance: a model at turn 40 guesses what turns 41 through 400 will need, and on long tasks that guess becomes risky. Prime Intellect's Recursive Language Models frame flips the relationship: the model operates on context as a resource instead of passively shrinking it, delegating to Python scripts and sub-LLMs that fetch, filter, or recompute the relevant slice once a concrete question exists. The piece concludes that for long-horizon agents it is often safer to keep raw context addressable and defer compression until a question is asked, using summaries as navigation maps rather than as the only remaining copy of the territory.

## Claims drawn from this source

- **Upfront summaries are lossy compression performed in advance.** A summary made at turn 40 asks the model to guess what turns 41 through 400 will need. On longer tasks that guess becomes riskier, and identifiers, rejected alternatives, constraints, exceptions, source citations, and edge cases can look unimportant when the summary is written and become important much later.
- **Summaries are useful as maps but become brittle when they replace the raw material.** A summary made early is a prediction about future relevance, and the longer the task runs, the more that prediction is tested. When the summary replaces the raw material, omitted information may no longer be recoverable, and the agent may guess or proceed as if the detail was never there.
- **Premature summaries produce predictable failure modes.** Examples: a coding agent compresses a file into a broad description like 'handles auth and logging' and later misses a rate-limit branch; a research agent turns sources into themes and loses which source supported which claim; a multi-day agent keeps a running decision summary with only chosen decisions and reopens settled questions.
- **Recursive Language Models delegate compression until a question exists.** The RLM framing lets the model delegate to Python scripts that query a large artifact (grep a log, count matches, extract rows, inspect a file section) and to sub-LLMs that read a large body of text and return a narrow answer, so the main model receives a result while the larger source stays available.
- **The difference from summarization is timing.** A conventional summary compresses before the question is known. Delegation delays compression until there is a specific question, so the model still filters but against a real need rather than an anticipated one.
- **Querying makes retrieval more inspectable than summarization.** If a script searches for an error string and returns zero matches, that result is itself information; an early summary that omitted the same string leaves the model unable to tell absence from compression.
- **Active context management trades up front cost for repeated retrieval cost and moves the failure point.** A summary is paid once; querying is paid repeatedly with latency and tool-call overhead. Active management also assumes the raw material remains reachable and the retrieval step can fail (wrong grep, wrong sub-LLM question, over-trusting a narrow result, poor indexing), so it shifts the main failure point from premature compression to retrieval quality.
- **Keep raw artifacts addressable and use summaries as maps, not substitutes.** For agents running for hours or days, keep the raw artifact reachable, give the model a way to query it, and treat context as something the agent can return to when the next question becomes clear rather than carry forever.

## Entities mentioned

- [[Entities/Concept/active-management|Active management]] (Concept)
- [[Entities/Concept/premature-compression|premature compression]] (Concept)
- [[Entities/Concept/raw-material|raw material]] (Concept)
- [[Entities/Concept/retrieval-quality|Retrieval quality]] (Concept)
- [[Entities/Concept/summaries-as-navigation-maps|summaries as navigation maps]] (Concept)
- [[Entities/Concept/summarization|Summarization]] (Concept)
- [[Entities/Method/python-scripts|Python scripts]] (Method)
- [[Entities/Method/querying|Querying]] (Method)
- [[Entities/Method/recursive-language-models|Recursive Language Models]] (Method)
- [[Entities/Tool/sub-llms|sub-LLMs]] (Tool)
- [[Entities/Organization/prime-intellect|Prime Intellect]] (Organization)
