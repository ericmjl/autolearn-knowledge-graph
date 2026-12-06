---
title: "SAS"
---

SAS is the single-agent LLM setting in the SAS-versus-MAS comparison for multi-hop reasoning, argued to be information-efficient because message passing between agents discards information.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]] — "single-agent (SAS) versus multi-agent (MAS) LLM systems"
- [[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]] — "SAS matched or beat Sequential, Debate, Parallel-roles, Ensemble, and Subtask-parallel at every budget above 100 tokens"

## Relations

- contrasts with [[Entities/Concept/mas|MAS]] — "single-agent (SAS) versus multi-agent (MAS) LLM systems" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- contrasts with [[Entities/Method/sequential|Sequential]] — "SAS anchors tightly to the question's lexical cues and sometimes drops the gold span in its final answer, while Sequential MAS over-explores and canvasses about twice as many entities" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- evaluated on [[Entities/Dataset/frames|FRAMES]] — "Across Qwen3-30B-A3B, DeepSeek-R1-Distill-Llama-70B, and Gemini 2.5 Flash/Pro on FRAMES and MuSiQue 4-hop, SAS is the best-performing system" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- evaluated on [[Entities/Dataset/frames|FRAMES]] — "In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop, SAS matched or beat Sequential" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- evaluated on [[Entities/Dataset/musique|MuSiQue]] — "Across Qwen3-30B-A3B, DeepSeek-R1-Distill-Llama-70B, and Gemini 2.5 Flash/Pro on FRAMES and MuSiQue 4-hop, SAS is the best-performing system" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- evaluated on [[Entities/Dataset/musique-4-hop|MuSiQue 4-hop]] — "In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop, SAS matched or beat Sequential" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- improves on [[Entities/Concept/mas|MAS]] — "SAS consistently matches or beats five MAS architectures" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- improves on [[Entities/Method/sequential|Sequential]] — "SAS matched or beat Sequential, Debate, Parallel-roles, Ensemble, and Subtask-parallel at every budget above 100 tokens" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- measured by [[Entities/Concept/thinking-tokens|thinking tokens]] — "SAS matched or beat Sequential, Debate, Parallel-roles, Ensemble, and Subtask-parallel at every budget above 100 tokens while consuming far fewer thinking tokens" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- improved on by [[Entities/Method/sequential|Sequential]] — "when tokens are masked or substituted at heavy levels (alpha=0.7), Sequential MAS becomes clearly better than SAS" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
