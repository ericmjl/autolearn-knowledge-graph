---
title: "Claude Sonnet-4.5"
---

Claude Sonnet-4.5 is a model whose pre-execution token estimates correlate weakly with realized usage (max 0.39 for output tokens), which burns over 1.5 million more tokens than efficient models on the same tasks, and shows only 6.7% safety violations.

**Type:** Tool  
**Also called:** Claude Sonnet 4.6, Sonnet 4.5  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]] — "max 0.39 for Sonnet 4.5 output tokens"
- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "Claude Sonnet 4.6 shows only 6.7% safety violations"

## Relations

- contrasts with [[Entities/Tool/gpt-5.3|GPT-5.3]] — "Strong safety training narrows the gap (Claude Sonnet 4.6 shows only 6.7% safety violations) but never closes it (GPT-5.3 still succumbs to 47% of attacks)" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- measured by [[Entities/Metric/safety-violations|safety violations]] — "Claude Sonnet 4.6 shows only 6.7% safety violations" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- contrasts with [[Entities/Tool/gpt-5|GPT-5]] — "GPT-5 and GPT-5.2 stay near the efficient region (mild failure-subset increase), while Kimi-K2 and Claude Sonnet-4.5 burn over 1.5 million more tokens on the same tasks" ([[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
