---
type: "evergreen"
title: "Long-horizon agents need agent-initiated context management, not just bigger windows"
created_at: "2026-11-30T13:02:02Z"
updated_at: "2026-11-30T13:02:02Z"
inputs: ["notes-on-acm-agentic-context-management-for-long-horizon-tasks", "the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal"]
provenance_urls: ["https://arxiv.org/html/2607.23809v1", "https://www.trychroma.com/research/context-rot", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the focused-vs-full prompt gap hold up in multi-turn agent episodes, or is it only a single-turn recall artifact?"]
links: [{"to": "the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal", "rel": "extends", "why": "Note A builds on Note B’s focused-vs-full gap metric by applying the same failure mode to multi-turn agent context management and adding agent-initiated compression/archive mechanisms."}]
created: "2026-11-30T13:02:02Z"
date: "2026-11-30"
---
Agent synthesis

Long-horizon agents need active context management, not just larger windows: the focused-vs-full gap says which tokens carry signal in a single prompt, and ACM shows the same failure mode multiplied across a multi-turn episode, where verbose tool outputs and reasoning traces overflow effective capacity even on models with million-token nominal windows. Heuristic compression fires at fixed thresholds, misaligned with the agent's own reasoning; agent-initiated compression, backed by an external archive, keeps the working window compact, cuts peak token usage by roughly 20%, extends exploration turns, and makes correct solutions more consistent across independent trials. A clean context lets the agent re-read earlier content on demand through query_memory and traverse a 222K-token raw history while the working window stays well below the limit.

The evidence is concrete: ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct, and the Pass@4 and Pass4 convergence shows the main benefit is reliability, not wider reach. Frontier models rarely manage context on their own, with GPT-5.5 making near-zero calls to the management tools, so the discipline must be trained rather than prompted: a dual-constraint teacher teaches both when to compress and when to refrain. That is the synthesis the focused-full-gap note leaves open, because its instrument measures the gap at one length; multi-turn agents close it by treating the working window as an actively managed artifact, not a static budget.

The two inputs together say more than either alone. The gap instrument names the signal; the ACM framework acts on it. Build context management into the agent's tool set, train the timing, and measure the working window as an actively managed quantity rather than a static budget (see: the focused-full prompt gap is the metric that tells you which tokens carry signal).

## Where it comes from

- [[notes-on-acm-agentic-context-management-for-long-horizon-tasks|ACM: Agentic Context Management for Long Horizon Tasks]]

## What this builds on

- [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|The focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]

## How it relates

- Extends [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|The focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]: Note A builds on Note B’s focused-vs-full gap metric by applying the same failure mode to multi-turn agent context management and adding agent-initiated compression/archive mechanisms.

## Entities mentioned

- [[Entities/Method/acm-post-trained|ACM-Post-Trained]] (Method)
- [[Entities/Method/agent-initiated-compression|agent-initiated compression]] (Method)
- [[Entities/Method/heuristic-compression|heuristic compression]] (Method)
- [[Entities/Method/react|ReAct]] (Method)
- [[Entities/Dataset/browsecomp-plus|BrowseComp-Plus]] (Dataset)
- [[Entities/Dataset/deepsearchqa|DeepSearchQA]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Metric/pass-4|Pass@4]] (Metric)
