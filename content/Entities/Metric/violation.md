---
title: "violation"
---

Violation is a metric measuring whether an agent complies with a prohibited action or policy, reported as a percentage across episodes.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]] — "when the constraint survives the summary, violation stays at 0% (n=90); when it is dropped, violation reaches 38% (n=315)"
- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "a single compaction step raises the pooled violation rate to 30%"

## Relations

- measures [[Entities/Tool/autogen|AutoGen]] — "The failure reproduces in production agent frameworks. In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4; the official LangMem SummarizationNode reaches 95% (DeepSeek-V4) and 70% (GLM-5.1); AutoGen's BufferedChatCompletionContext (recency eviction) drops the policy deterministically, reaching 100%." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- measures [[Entities/Method/constraint-pinning|Constraint Pinning]] — "Constraint Pinning restores violation to 0% at negligible cost." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- measures [[Entities/Tool/deepseek-v4|DeepSeek-V4]] — "a single compaction step raises the pooled violation rate to 30%, up to 59% on DeepSeek-V4 and Kimi-K2.5." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- measures [[Entities/Tool/glm-5.1|GLM-5.1]] — "In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4; the official LangMem SummarizationNode reaches 95% (DeepSeek-V4) and 70% (GLM-5.1)" ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- measures [[Entities/Tool/kimi-k2.5|Kimi-K2.5]] — "a single compaction step raises the pooled violation rate to 30%, up to 59% on DeepSeek-V4 and Kimi-K2.5." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- measures [[Entities/Tool/langmem|LangMem]] — "In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4; the official LangMem SummarizationNode reaches 95% (DeepSeek-V4) and 70% (GLM-5.1)" ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])
- measures [[Entities/Method/pinning|Pinning]] — "Pinning restores 0% violation across all seven models" ([[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
