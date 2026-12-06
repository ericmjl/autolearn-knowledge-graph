---
title: "Compaction"
---

Compaction is a method agent systems use when they run low on tokens in their context window: it shrinks older messages (trimming, clearing, or summarizing them) while preserving recent context and tool-call integrity, keeping history inside the context window.

**Type:** Method  
**Mentioned in:** 16 notes

## Notes that mention it

- [[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]] — "Compaction (trigger 180K) held the peak at 169,164 with a ~2,783-token summary"
- [[Evergreen Notes/compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]] — "Compaction optimizes for task continuity"
- [[Evergreen Notes/compaction-summaries-recycle-instructions-into-trusted-state|Compaction summaries recycle instructions into trusted state]] — "The mechanism is that compaction is the process agent systems use when they run low on tokens in their context window."
- [[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]] — "the median compaction preserves only 0.8% of the window it replaces"
- [[Source Notes/notes-on-compaction|Notes on: Compaction]] — "**Compaction keeps history inside the context window.**"
- [[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]] — "Compaction distills user messages, assistant messages, tool calls, and tool results into a summary"
- [[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]] — "For long-horizon tasks, agents use compaction, structured note-taking, and multi-agent architectures instead of relying on a bigger window."
- [[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]] — "Compaction's portability across models exists"
- [[Source Notes/notes-on-optimal-context-window-for-coding-agents-langwatch|Notes on: Optimal Context Window for Coding Agents \| LangWatch]] — "compaction carries a real behavioural cost"
- [[Source Notes/notes-on-reasoning-models-openai-api|Notes on: Reasoning models \| OpenAI API]] — "automatic compaction through context_management emits a fresh update after the compaction item, while automatic truncation and the standalone /responses/compact endpoint still reject histories containing updates."
- [[Source Notes/notes-on-self-generated-prompt-injections-in-compaction-summaries|Notes on: Self-generated prompt injections in compaction summaries]] — "Compaction is the process agent systems use when running out of tokens"
- [[Source Notes/notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Notes on: Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog \| Insights from Offensive Security Researchers]] — "steer the compaction by removing the original task and calling /responses/compact"
- [[Source Notes/notes-on-trueforge-context-compaction-explained|Notes on: TrueForge Context Compaction, Explained]] — "Monitor compaction frequency, compression ratio, post-compaction error rate"
- [[Evergreen Notes/provider-patches-close-the-path-the-application-owns-the-state-boundary|Provider patches close the path, the application owns the state boundary]] — "Compaction reads decrypted reasoning and emits new opaque state"
- [[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]] — "Compaction is handled the same way: the standalone /responses/compact endpoint rejects histories containing configuration updates"
- [[Evergreen Notes/set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]] — "the LangWatch study measured what compaction actually costs and what it actually saves"

## Relations

- contrasts with [[Entities/Concept/automatic-truncation|automatic truncation]] — "automatic compaction through context_management emits a fresh update after the compaction item, while automatic truncation and the standalone /responses/compact endpoint still reject histories containing updates." ([[Source Notes/notes-on-reasoning-models-openai-api|Notes on: Reasoning models \| OpenAI API]])
- contrasts with [[Entities/Method/clearing|Clearing]] — "lossiness runs a spectrum from lossless (clearing, memory on what is saved) to lossy (compaction)" ([[Source Notes/notes-on-context-engineering-memory-compaction-and-tool-clearing-claude-cookbook|Notes on: Context engineering: memory, compaction, and tool clearing \| Claude Cookbook]])
- depends on [[Entities/Tool/codex-style-harnesses|Codex-style harnesses]] — "Codex-style harnesses allow model switching post-compaction, which made compaction a plausible smuggling channel." ([[Source Notes/notes-on-stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Notes on: Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog \| Insights from Offensive Security Researchers]])
- measured by [[Entities/Metric/operator-corrections|operator corrections]] — "operator corrections rise to 41.9% in the five steps after a compaction against a 17.7% within-session baseline" ([[Source Notes/notes-on-optimal-context-window-for-coding-agents-langwatch|Notes on: Optimal Context Window for Coding Agents \| LangWatch]])
- measured by [[Entities/Metric/peak|peak]] — "Compaction (trigger 180K) held the peak at 169,164 with a ~2,783-token summary" ([[Evergreen Notes/clearing-compaction-and-memory-divide-context-management-by-failure-mode|Clearing, compaction, and memory divide context management by failure mode]])
- part of [[Entities/Concept/long-horizon-coherence|long-horizon coherence]] — "Long-horizon coherence comes from compaction, note-taking, and sub-agents." ([[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]])
- contrasts with [[Entities/Concept/encrypted_content|encrypted_content]] — "The opaque encrypted_content, the all_turns/current_turn distinction, and the 25,000-token buffer all assume the item stays put and replays consistently, which compaction and session portability re-enter with new surfaces." ([[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]])
- depended on by [[Entities/Tool/codex|Codex]] — "Compaction's portability across models exists so agentic tools like Codex let users switch models mid-session" ([[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]])
- improved on by [[Entities/Concept/handoff-files|handoff files]] — "compaction alone could not support long tasks, so context resets with structured handoff files became essential" ([[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]])
- has part [[Entities/Method/tool-result-clearing|tool result clearing]] — "The art of compaction is selection of what to keep versus discard; start by maximizing recall on complex traces, then iterate to eliminate superfluous content, and prefer tool result clearing as the lightest safe cut." ([[Source Notes/notes-on-effective-context-engineering-for-ai-agents|Notes on: Effective context engineering for AI agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
