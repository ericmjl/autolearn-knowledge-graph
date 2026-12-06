---
title: "Llama-based judges"
---

Llama-based judges are Llama models used for judgment/evaluation; Splunk reports 3B and 8B versions cost $0.02 per million tokens and match GPT-4o F1 at much lower latency.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk|Notes on: LLM Judges vs. SLM Judges: When To Use Which \| Splunk]] — "Splunk's 3B and 8B Llama-based judges cost $0.02 per million tokens"
- [[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]] — "3B and 8B Llama-based judges cost $0.02 per million tokens"

## Relations

- contrasts with [[Entities/Tool/gpt-4o|GPT-4o]] — "Splunk's 3B and 8B Llama-based judges cost $0.02 per million tokens, about 125x cheaper than GPT-4o, matching F1 (0.95 vs 0.94) at 152ms average latency against 3,200ms." ([[Source Notes/notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk|Notes on: LLM Judges vs. SLM Judges: When To Use Which \| Splunk]])
- contrasts with [[Entities/Tool/gpt-4o|GPT-4o]] — "The evidence comes from Splunk: 3B and 8B Llama-based judges cost $0.02 per million tokens, roughly 125x cheaper than GPT-4o, matching its F1 (0.95 vs 0.94)" ([[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]])
- measured by [[Entities/Metric/f1|F1]] — "Splunk's 3B and 8B Llama-based judges cost $0.02 per million tokens, about 125x cheaper than GPT-4o, matching F1 (0.95 vs 0.94) at 152ms average latency against 3,200ms." ([[Source Notes/notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk|Notes on: LLM Judges vs. SLM Judges: When To Use Which \| Splunk]])
- measured by [[Entities/Metric/f1|F1]] — "The evidence comes from Splunk: 3B and 8B Llama-based judges cost $0.02 per million tokens, roughly 125x cheaper than GPT-4o, matching its F1 (0.95 vs 0.94)" ([[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]])
- measured by [[Entities/Metric/latency|latency]] — "The evidence comes from Splunk: 3B and 8B Llama-based judges cost $0.02 per million tokens, roughly 125x cheaper than GPT-4o, matching its F1 (0.95 vs 0.94) at 152ms average latency against 3,200ms" ([[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
