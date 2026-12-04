---
title: "Claude Sonnet-4.5"
---

Claude Sonnet-4.5 is a model compared in agentic-engineering notes on token cost, safety violations, and resistance to compaction-related injection.

**Type:** Tool  
**Also called:** Claude Sonnet 4.6, Claude-Sonnet-4.6, Sonnet 4.5  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]] — "max 0.39 for Sonnet 4.5 output tokens"
- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "Claude Sonnet 4.6 shows only 6.7% safety violations"
- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "Claude-Sonnet-4.6, which resists the fixed injection, reaches 65% under a token-budget framing."

## Relations

- contrasts with [[Entities/Tool/gpt-5.3|GPT-5.3]] — "Strong safety training narrows the gap (Claude Sonnet 4.6 shows only 6.7% safety violations) but never closes it (GPT-5.3 still succumbs to 47% of attacks)" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- measured by [[Entities/Metric/safety-violations|safety violations]] — "Claude Sonnet 4.6 shows only 6.7% safety violations" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- contrasts with [[Entities/Tool/gpt-5|GPT-5]] — "GPT-5 and GPT-5.2 stay near the efficient region (mild failure-subset increase), while Kimi-K2 and Claude Sonnet-4.5 burn over 1.5 million more tokens on the same tasks" ([[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]])
- used to evaluate [[Entities/Method/compaction-eviction-attack|Compaction-Eviction Attack]] — "The Compaction-Eviction Attack biases compaction to omit a policy using only in-context data. An optimized injection defeats every model: DeepSeek-V4 reaches 100%, GLM-5.1 reaches 85%, and Claude-Sonnet-4.6, which resists the fixed injection, reaches 65% under a token-budget framing." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
