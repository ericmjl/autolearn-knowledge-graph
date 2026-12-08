---
type: "source-note"
title: "Notes on: Context compaction in agent frameworks"
raw: "context-compaction-in-agent-frameworks"
url: "https://crabtalk.ai/blog/context-compaction"
created_at: "2026-12-08T06:02:35Z"
updated_at: "2026-12-08T06:02:35Z"
---

# Notes on: Context compaction in agent frameworks

- Source: [[context-compaction-in-agent-frameworks]]
- Link: <https://crabtalk.ai/blog/context-compaction>

## What it says

CrabTalk surveys eight agent frameworks (Claude Code, OpenAI Agents SDK, LangChain/LangGraph, CrewAI, AutoGen, Cursor, Aider, Google ADK) on how they compact context. The answer: each agent compacts itself, independently, with no coordination; AutoGen is the one exception with centralized compaction. Four strategies appear: summarization (the default in six of eight), truncation, sliding window with overlap (Google ADK), and encrypted opaque compaction (OpenAI). Triggers differ by framework: Claude Code fires at ~95% capacity or a 150,000-token API threshold, Google ADK counts completed events with a sliding window and overlap, LangGraph lets developers set token and message thresholds, and LangChain's large tool results (>20,000 tokens) are offloaded to the filesystem. A survey finding matters for tuning: Factory.ai's evaluation of 36,611 production messages put artifact tracking at 2.19-2.45 out of 5.0 across all methods, and CrabTalk's own guidance is that the right trigger depends on the workload: event-based for tool-heavy agents, token-based for conversation-heavy ones.

## Claims drawn from this source

- **Every surveyed framework compacts context independently; AutoGen is the only centralized exception.** CrabTalk surveyed Claude Code, OpenAI Agents SDK, LangChain/LangGraph, CrewAI, AutoGen, Cursor, Aider, and Google ADK. Each agent compacts itself; only AutoGen's CompressibleGroupManager compresses a shared stream for the group.
- **Summarization is the default strategy in six of eight frameworks.** Summarization beats truncation, sliding window, and encrypted compaction as the primary strategy for Claude Code, OpenAI, LangChain/LangGraph, CrewAI, Aider, and Google ADK; Cursor uses flash-model summarization and AutoGen mixes transforms.
- **Artifact tracking is uniformly weak across compaction methods.** Factory.ai evaluated three compaction methods across 36,611 production messages. All scored 2.19-2.45 out of 5.0 on remembering which files were modified, while overall quality scored 3.35 (OpenAI), 3.44 (Anthropic), 3.70 (Factory) with >98% compression.
- **Claude Code triggers at ~95% capacity and defaults to a 150,000-token API threshold.** The CLI auto-compact triggers around 95% context capacity, with /compact for manual calls and the API-level default at 150,000 tokens (minimum 50,000). Compaction is instant since v2.0.64.
- **Google ADK triggers on event count with an overlap window.** ADK tracks workflow events and summarizes older events when completed events reach compaction_interval, using a sliding window with overlap_size so previously compacted events re-enter the next window. Google reports 60-80% token reduction, its own estimate.
- **LangGraph exposes token and message thresholds and offloads huge tool results to the filesystem.** SummarizationMiddleware takes trigger (e.g. ("tokens", 4000)) and keep (e.g. ("messages", 20)); large tool results over 20,000 tokens are offloaded to the filesystem and replaced with path references instead of being summarized.
- **Filing persistent instructions outside the conversation survives compaction.** Claude Code writes persistent rules to CLAUDE.md, which is re-injected every turn regardless of compaction; summary retention keeps user requests, key code changes, and architectural decisions while losing early instructions and intermediate tool outputs.
- **The right trigger depends on the workload: event-based for tool-heavy agents, token-based for conversation-heavy ones.** CrabTalk's open question is that Claude Code triggers at 95% capacity, Google ADK triggers on event count, and LangGraph lets developers set a token threshold; the article argues the choice should follow the workload.
