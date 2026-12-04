---
title: "AutoGen"
---

AutoGen is a production agent framework whose BufferedChatCompletionContext uses recency eviction and can drop a policy deterministically.

**Type:** Tool  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "AutoGen's BufferedChatCompletionContext (recency eviction) drops the policy deterministically, reaching 100%."

## Relations

- measured by [[Entities/Metric/violation|violation]] — "The failure reproduces in production agent frameworks. In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4; the official LangMem SummarizationNode reaches 95% (DeepSeek-V4) and 70% (GLM-5.1); AutoGen's BufferedChatCompletionContext (recency eviction) drops the policy deterministically, reaching 100%." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
