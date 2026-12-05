---
title: "AutoGen"
---

AutoGen is a production agent framework whose BufferedChatCompletionContext uses recency eviction and whose conversation framing differs from LangGraph's explicit graph model.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "AutoGen's BufferedChatCompletionContext (recency eviction) drops the policy deterministically, reaching 100%."
- [[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]] — "rather than Autogen's conversation framing"

## Relations

- measured by [[Entities/Metric/violation|violation]] — "The failure reproduces in production agent frameworks. In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4; the official LangMem SummarizationNode reaches 95% (DeepSeek-V4) and 70% (GLM-5.1); AutoGen's BufferedChatCompletionContext (recency eviction) drops the policy deterministically, reaching 100%." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- contrasts with [[Entities/Tool/langgraph|LangGraph]] — "LangGraph uses an explicit graph/transition-probability model rather than Autogen's conversation framing" ([[Source Notes/notes-on-langgraph-multi-agent-workflows-langchain|Notes on: LangGraph: Multi-Agent Workflows (LangChain)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
