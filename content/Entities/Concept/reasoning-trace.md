---
title: "reasoning trace"
---

A reasoning trace is the chain of reasoning an LLM produces, used to monitor exploits, interleaved with actions in ReAct, and sometimes extracted or replayed.

**Type:** Concept  
**Also called:** Reasoning Traces, reasoning traces  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/chain-of-thought-monitoring-catches-hack-presence-but-training-against-it-hides-the-intent|Chain-of-thought monitoring catches hack presence, but training against it hides the intent]] — "a plain LLM monitor given the reasoning trace flags exploits"
- [[Source Notes/notes-on-detecting-and-preventing-distillation-attacks|Notes on: Detecting and preventing distillation attacks]] — "Moonshot (Kimi models) employed hundreds of fraudulent accounts across multiple access pathways, and in a later phase attempted to extract and reconstruct Claude's reasoning traces."
- [[Source Notes/notes-on-react-synergizing-reasoning-and-acting-in-language-models-yao-et-al-iclr-2023|Notes on: ReAct: Synergizing Reasoning and Acting in Language Models (Yao et al., ICLR 2023)]] — "ReAct interleaves reasoning traces and task-specific actions so an LLM can both plan and act, rather than treating reasoning and acting as separate modules."
- [[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis-f48808|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]] — "Stealing Reasoning Traces from Proprietary LLM APIs"
- [[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]] — "models appear to treat their own reasoning traces as sacrosanct"

## Relations

- depended on by [[Entities/Method/chain-of-thought-monitoring|Chain-of-thought monitoring]] — "Chain-of-thought monitoring gives a monitoring stack a cheap, effective presence detector for reward hacking: a plain LLM monitor given the reasoning trace flags exploits" ([[Evergreen Notes/chain-of-thought-monitoring-catches-hack-presence-but-training-against-it-hides-the-intent|Chain-of-thought monitoring catches hack presence, but training against it hides the intent]])
- depended on by [[Entities/Method/prompt-injection|prompt-injection]] — "Reasoning traces are treated as sacrosanct and unlock prompt injection." ([[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
