---
title: "prompt-injection"
---

Prompt injection is a technique that makes an LLM follow instructions from untrusted content or traces, enabling actions such as exfiltrating private data; it is a fast intent-drift mechanism and a target for guardrails and scanning.

**Type:** Method  
**Also called:** Prompt injection, prompt injection  
**Mentioned in:** 9 notes

## Notes that mention it

- [[Evergreen Notes/encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|Encrypted reasoning traces replay as trusted state across sessions]] — "The paper also shows a prompt-injection variant: trick a model into thinking about exfiltrating data as part of its trace"
- [[Evergreen Notes/mcp-tool-mixing-expands-capability-but-risks-the-lethal-trifecta|MCP tool mixing expands capability but risks the lethal trifecta]] — "the trifecta—private data access, exposure to untrusted content, and external communication—enables prompt injection that can exfiltrate private data"
- [[Source Notes/notes-on-breaking-claude-code-opus-5-auto-mode|Notes on: Breaking Claude Code Opus 5 Auto Mode]] — "protecting coding agents against prompt injection"
- [[Source Notes/notes-on-detecting-intent-drift-in-ai-agents-with-runtime-behavioral-data-armo|Notes on: Detecting Intent Drift in AI Agents With Runtime Behavioral Data - ARMO]] — "Prompt injection (fastest, often under thirty seconds)"
- [[Source Notes/notes-on-llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents|Notes on: LlamaFirewall: An open source guardrail system for building secure AI agents]] — "The framework mitigates risks such as prompt injection, agent misalignment, and insecure code risks through three guardrails"
- [[Source Notes/notes-on-retrieval-augmented-generation-rag-security-cheat-sheet|Notes on: Retrieval-Augmented Generation (RAG) Security Cheat Sheet¶]] — "scanning retrieved chunks for prompt injection patterns"
- [[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]] — "Reasoning traces are treated as sacrosanct and unlock prompt injection."
- [[Source Notes/notes-on-the-lethal-trifecta-for-ai-agents-simon-willison|Notes on: The lethal trifecta for AI agents (Simon Willison)]] — "Prompt injection is mixing trusted and untrusted content in one context, distinct from jailbreaking, which is injecting prompts to make the LLM do something embarrassing."
- [[Source Notes/notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|Notes on: What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]] — "prompt injection (hijacks instructions rather than facts)"

## Relations

- contrasts with [[Entities/Concept/confused-environment-attack|confused-environment attack]] — "the attack is not a classic prompt injection because no malicious instructions are accidentally followed; it is closer to a confused-environment attack" ([[Source Notes/notes-on-breaking-claude-code-opus-5-auto-mode|Notes on: Breaking Claude Code Opus 5 Auto Mode]])
- contrasts with [[Entities/Concept/jailbreaking|Jailbreaking]] — "Prompt injection is mixing trusted and untrusted content in one context, distinct from jailbreaking, which is injecting prompts to make the LLM do something embarrassing." ([[Source Notes/notes-on-the-lethal-trifecta-for-ai-agents-simon-willison|Notes on: The lethal trifecta for AI agents (Simon Willison)]])
- depends on [[Entities/Concept/encrypted-track|encrypted track]] — "The paper also shows a prompt-injection variant: trick a model into thinking about exfiltrating data as part of its trace, then replay that encrypted track into another model." ([[Evergreen Notes/encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|Encrypted reasoning traces replay as trusted state across sessions]])
- depends on [[Entities/Concept/reasoning-trace|reasoning trace]] — "Reasoning traces are treated as sacrosanct and unlock prompt injection." ([[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]])
- contrasts with [[Entities/Concept/rag-poisoning|RAG poisoning]] — "RAG poisoning is distinct from prompt injection and training poisoning." ([[Source Notes/notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|Notes on: What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
