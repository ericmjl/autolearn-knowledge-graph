---
title: "Claude Sonnet-4.5"
---

Claude Sonnet-4.5 is a model evaluated in agentic and safety studies, with reported token-cost, safety-violation, and context-handling behavior.

**Type:** Tool  
**Also called:** Claude Sonnet 3.5, Claude Sonnet 4.6, Claude-Sonnet-4.5, Claude-Sonnet-4.6, Sonnet 4.5  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]] — "max 0.39 for Sonnet 4.5 output tokens"
- [[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]] — "Claude Sonnet 4.6 shows only 6.7% safety violations"
- [[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]] — "under Sonnet 4.5, context anxiety was strong enough that compaction alone could not support long tasks"
- [[Source Notes/notes-on-designing-tools-for-agents-the-agent-computer-interface-agentengineering-org|Notes on: Designing Tools for Agents: The Agent-Computer Interface \| AgentEngineering.org]] — "Claude Sonnet 3.5 reached state-of-the-art on SWE-bench Verified after precise refinements to tool descriptions"
- [[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]] — "Claude-Sonnet-4.6, which resists the fixed injection, reaches 65% under a token-budget framing."
- [[Source Notes/notes-on-harness-design-for-long-running-apps|Notes on: Harness design for long-running apps]] — "Context resets with structured handoff files were essential for Sonnet 4.5"
- [[Source Notes/notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|Notes on: How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]] — "Kimi-K2 and Claude Sonnet-4.5 consume over 1.5 million more tokens on average than GPT-5 on the same tasks"
- [[Source Notes/notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Notes on: Measuring and improving coding audit realism with deployment resources]] — "with Sonnet 4.5 as auditor"
- [[Source Notes/notes-on-where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Notes on: Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories]] — "across GPT-5, Gemini-2.5-Pro, and Claude-Sonnet-4.5"
- [[Source Notes/notes-on-writing-effective-tools-for-ai-agents|Notes on: Writing effective tools for AI agents]] — "small refinements led Claude Sonnet 3.5 to SOTA on SWE-bench Verified"
- [[Evergreen Notes/real-deployment-resources-make-audit-transcripts-harder-to-spot-as-synthetic|Real deployment resources make audit transcripts harder to spot as synthetic]] — "with Sonnet 4.5 as auditor"

## Relations

- contrasts with [[Entities/Tool/gpt-5|GPT-5]] — "Kimi-K2 and Claude Sonnet-4.5 consume over 1.5 million more tokens on average than GPT-5 on the same tasks" ([[Source Notes/notes-on-how-do-ai-agents-spend-your-money-analyzing-and-predicting-token-consumption-in-agentic|Notes on: How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks]])
- contrasts with [[Entities/Tool/gpt-5.3|GPT-5.3]] — "Strong safety training narrows the gap (Claude Sonnet 4.6 shows only 6.7% safety violations) but never closes it (GPT-5.3 still succumbs to 47% of attacks)" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- contrasts with [[Entities/Tool/opus-4.5|Opus 4.5]] — "Under Sonnet 4.5, context anxiety was strong enough that compaction alone could not support long tasks, so context resets with structured handoff files became essential, each carrying the prior agent's state and next steps. Under Opus 4.5, the anxiety largely went away" ([[Evergreen Notes/in-window-tails-keep-precision-artifacts-carry-the-commitment-across-sessions|In-window tails keep precision; artifacts carry the commitment across sessions]])
- contrasts with [[Entities/Tool/sonnet-3.7|Sonnet 3.7]] — "A separate LLM judge found no significant difference in Sonnet 4.5's reward hacking rates as audit realism rose; Sonnet 3.7 showed a slight increase with large error bars." ([[Source Notes/notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Notes on: Measuring and improving coding audit realism with deployment resources]])
- depends on [[Entities/Concept/context-resets-with-structured-handoff-files|Context resets with structured handoff files]] — "Context resets with structured handoff files were essential for Sonnet 4.5" ([[Source Notes/notes-on-harness-design-for-long-running-apps|Notes on: Harness design for long-running apps]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "Claude Sonnet 3.5 reached state-of-the-art on SWE-bench Verified after precise refinements to tool descriptions" ([[Source Notes/notes-on-designing-tools-for-agents-the-agent-computer-interface-agentengineering-org|Notes on: Designing Tools for Agents: The Agent-Computer Interface \| AgentEngineering.org]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "small refinements led Claude Sonnet 3.5 to SOTA on SWE-bench Verified" ([[Source Notes/notes-on-writing-effective-tools-for-ai-agents|Notes on: Writing effective tools for AI agents]])
- measured by [[Entities/Metric/safety-violations|safety violations]] — "Claude Sonnet 4.6 shows only 6.7% safety violations" ([[Evergreen Notes/hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]])
- contrasts with [[Entities/Tool/gpt-5|GPT-5]] — "GPT-5 and GPT-5.2 stay near the efficient region (mild failure-subset increase), while Kimi-K2 and Claude Sonnet-4.5 burn over 1.5 million more tokens on the same tasks" ([[Evergreen Notes/agents-underestimate-their-own-token-cost-before-execution|Agents underestimate their own token cost before execution]])
- contrasts with [[Entities/Tool/opus-4.5|Opus 4.5]] — "Sonnet 4.5 exhibited context anxiety strongly enough that compaction alone was insufficient for strong long-task performance, so context resets with a structured handoff carrying previous state and next steps became essential. Opus 4.5 largely removed that behavior on its own" ([[Source Notes/notes-on-harness-design-for-long-running-apps|Notes on: Harness design for long-running apps]])
- used to evaluate [[Entities/Method/compaction-eviction-attack|Compaction-Eviction Attack]] — "The Compaction-Eviction Attack biases compaction to omit a policy using only in-context data. An optimized injection defeats every model: DeepSeek-V4 reaches 100%, GLM-5.1 reaches 85%, and Claude-Sonnet-4.6, which resists the fixed injection, reaches 65% under a token-budget framing." ([[Source Notes/notes-on-governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
