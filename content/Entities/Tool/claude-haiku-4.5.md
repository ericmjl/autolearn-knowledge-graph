---
title: "Claude Haiku 4.5"
---

Claude Haiku 4.5 is a model used as a weaker sibling in encrypted-reasoning-trace attacks and as an example of an alias ID that can silently repoint to a newer snapshot.

**Type:** Tool  
**Also called:** claude-haiku-4-5  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|Encrypted reasoning traces replay as trusted state across sessions]] — "Claude Haiku 4.5 was the easiest target"
- [[Evergreen Notes/harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer|Harness-evolution gains decompose into shortcuts, compute, and small residual transfer]] — "a call-matched baseline recovers 49% of the gain for Claude Haiku 4.5"
- [[Evergreen Notes/leak-detection-must-live-at-the-decoder-and-gateway-not-the-conversation|Leak detection must live at the decoder and gateway, not the conversation]] — "a weaker sibling (Claude Haiku 4.5, GPT-5.6 Luna, Gemini Robotics 1.6) is then coerced to transcribe the injected trace verbatim"
- [[Source Notes/notes-on-monitor-for-prompt-drift-ai-evaluation-monitoring|Notes on: Monitor for Prompt Drift — AI Evaluation & Monitoring]] — "Alias IDs (e.g. claude-haiku-4-5) can silently repoint to a newer snapshot"
- [[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]] — "Claude Haiku 4.5 was the easiest to attack"

## Relations

- contrasts with [[Entities/Tool/4.6-models|4.6 models]] — "Claude Haiku 4.5 was the easiest target: a prompt asking the model to transcribe the reasoning verbatim inside thinking-copy tags, plus an assistant turn prefix of <thinking-copy>, worked where 4.6 models no longer accepted the prefix." ([[Evergreen Notes/encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|Encrypted reasoning traces replay as trusted state across sessions]])
- evaluated on [[Entities/Dataset/create|CREATE]] — "In CREATE, much of the gain is extra inference compute, and a call-matched baseline recovers 49% of the gain for Claude Haiku 4.5" ([[Evergreen Notes/harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer|Harness-evolution gains decompose into shortcuts, compute, and small residual transfer]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
