---
title: "ReAct"
---

ReAct is a method that interleaves reasoning with actions or retrieval so an agent can reason, act, and observe across turns, improving context-dependent discrimination and reducing hallucination and error propagation.

**Type:** Method  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]] — "ReAct agents that reason, pull callers/callees, and observe beat plain LLMs"
- [[Evergreen Notes/adaptive-width-and-depth-hold-in-multi-turn-agentic-loops|Adaptive width and depth hold in multi-turn agentic loops]] — "the allocator chooses where to spend budget across turns of a ReAct rollout"
- [[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]] — "In "ReAct: Synergizing Reasoning and Acting in Language Models," this interleaving improves"
- [[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct"
- [[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]] — "lifting Qwen3.5-9B by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over the ReAct baseline"

## Relations

- evaluated on [[Entities/Dataset/fever|Fever]] — "In "ReAct: Synergizing Reasoning and Acting in Language Models," this interleaving improves over strong baselines across question answering, fact verification, and interactive decision-making, produces more interpretable human-like trajectories, and on HotpotQA and Fever helps overcome hallucination and error propagation prevalent in chain-of-thought reasoning by interacting with a simple Wikipedia API." ([[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]])
- evaluated on [[Entities/Dataset/hotpotqa|HotpotQA]] — "In "ReAct: Synergizing Reasoning and Acting in Language Models," this interleaving improves over strong baselines across question answering, fact verification, and interactive decision-making, produces more interpretable human-like trajectories, and on HotpotQA and Fever helps overcome hallucination and error propagation prevalent in chain-of-thought reasoning by interacting with a simple Wikipedia API." ([[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]])
- evaluated on [[Entities/Dataset/jitvul|JitVul]] — "In the JitVul pairwise vulnerability benchmark, ReAct agents that reason, pull callers/callees, and observe beat plain LLMs" ([[Evergreen Notes/adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]])
- improves on [[Entities/Method/chain-of-thought-reasoning|chain-of-thought reasoning]] — "In "ReAct: Synergizing Reasoning and Acting in Language Models," this interleaving improves over strong baselines across question answering, fact verification, and interactive decision-making, produces more interpretable human-like trajectories, and on HotpotQA and Fever helps overcome hallucination and error propagation prevalent in chain-of-thought reasoning by interacting with a simple Wikipedia API." ([[Evergreen Notes/interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]])
- measured by [[Entities/Metric/pairwise-accuracy|Pairwise accuracy]] — "ReAct agents that reason, pull callers/callees, and observe beat plain LLMs and dependency-augmented LLMs on pairwise accuracy" ([[Evergreen Notes/adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]])
- improved on by [[Entities/Method/acm-post-trained|ACM-Post-Trained]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]])
- improved on by [[Entities/Method/acm-post-trained|ACM-Post-Trained]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
