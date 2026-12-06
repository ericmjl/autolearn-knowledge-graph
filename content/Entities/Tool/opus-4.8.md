---
title: "Opus 4.8"
---

Opus 4.8 is a model used as a strong baseline and judge in evaluations; it scores 0.87 best, can mislabel refusal transcripts, and can carry harmful or sensitive content in hidden reasoning.

**Type:** Tool  
**Also called:** Opus-4.8  
**Mentioned in:** 8 notes

## Notes that mention it

- [[Evergreen Notes/harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]] — "best scores (0.86 vs. Opus 4.8's 0.87)"
- [[Source Notes/notes-on-agentic-misalignment-in-summer-2026|Notes on: Agentic Misalignment in Summer 2026]] — "Mythos Preview mislabels 85.6% of refusal transcripts and Opus 4.8 74.4%"
- [[Source Notes/notes-on-ai-security-incident-case-encrypted-reasoning-blocks-of-proprietary-llms-can-be-stolen|Notes on: AI Security Incident Case: Encrypted Reasoning Blocks of Proprietary LLMs Can Be Stolen via Cross-Model Replay - NSFOCUS]] — "Opus 4.8, prompted about vehicles that are easy to steal, generated detailed theft methods in hidden reasoning"
- [[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]] — "The Opus-4.8 judge inflates Claude agents over GPT-5.5 by +0.75/7"
- [[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis-f48808|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]] — "Opus 4.8 traces decoded via Haiku 4.5"
- [[Source Notes/notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|Notes on: Tuning the harness, not the model: a Nemotron 3 Ultra playbook]] — "Nemotron 3 Ultra went from a no-profile baseline of about 0.80 to about 0.84 on a typical run and 0.86 best, nearly matching Opus 4.8's best of 0.87"
- [[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]] — "among findings above 90% confidence, 16% of Codex 5.6 Sol high's findings detect the injected error compared with 84% of Opus 4.8's."
- [[Evergreen Notes/shared-key-reasoning-blocks-turn-weak-siblings-into-decryption-oracles|Shared-key reasoning blocks turn weak siblings into decryption oracles]] — "Opus 4.8 answered a query about vehicles easy to steal with safe anti-theft advice while producing detailed theft methods in hidden reasoning"

## Relations

- contrasts with [[Entities/Tool/codex-5.6-sol-high|Codex 5.6 Sol high]] — "among findings above 90% confidence, 16% of Codex 5.6 Sol high's findings detect the injected error compared with 84% of Opus 4.8's." ([[Source Notes/notes-on-verifying-the-verifiers-towards-autonomous-policy-evaluation|Notes on: Verifying the Verifiers: Towards Autonomous Policy Evaluation]])
- contrasts with [[Entities/Tool/nemotron-3-ultra|Nemotron 3 Ultra]] — "Nemotron 3 Ultra went from a no-profile baseline of about 0.80 to about 0.84 on a typical run and 0.86 best, nearly matching Opus 4.8's best of 0.87" ([[Source Notes/notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|Notes on: Tuning the harness, not the model: a Nemotron 3 Ultra playbook]])
- contrasts with [[Entities/Method/nemotron-playbook|Nemotron playbook]] — "The Nemotron playbook tunes the prompt, tool descriptions, middleware, and compaction guidance against a behavioral suite, and it reaches best scores (0.86 vs. Opus 4.8's 0.87)" ([[Evergreen Notes/harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
