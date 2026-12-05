---
type: "source-note"
title: "Notes on: LlamaFirewall: An open source guardrail system for building secure AI agents"
raw: "llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents"
url: "https://arxiv.org/abs/2505.03574"
created_at: "2026-12-05T20:03:43Z"
updated_at: "2026-12-05T20:03:43Z"
created: "2026-12-05T20:03:43Z"
date: "2026-12-05"
---
- Archived full text: [[llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents|Full archived text, with credits]]
- Link: <https://arxiv.org/abs/2505.03574>

## What it says

The authors of the LlamaFirewall paper argue that LLMs have moved past simple chatbots into autonomous agents that edit production code, orchestrate workflows, and take higher-stakes actions on untrusted inputs like webpages and emails, and that fine-tuning or chatbot-focused guardrails do not fully address these risks. Their answer is LlamaFirewall, an open-source security-focused guardrail framework that serves as a final layer of defense, combining three guardrails (PromptGuard 2, Agent Alignment Checks, and CodeShield) plus easy-to-use customizable scanners.

## Claims drawn from this source

- **LLMs have moved into autonomous agents.** LLMs have evolved from simple chatbots into autonomous agents capable of performing complex tasks such as editing production code, orchestrating workflows, and taking higher-stakes actions based on untrusted inputs like webpages and emails.
- **Fine-tuning and chatbot guardrails do not cover the new risks.** Existing security measures, such as model fine-tuning or chatbot-focused guardrails, do not fully address the risks that autonomous agents create.
- **Deterministic solutions do not exist.** Given the higher stakes and the absence of deterministic solutions to mitigate these risks, there is a critical need for a real-time guardrail monitor to serve as a final layer of defense.
- **LlamaFirewall combines three guardrails.** The framework mitigates risks such as prompt injection, agent misalignment, and insecure code risks through three guardrails: PromptGuard 2, a universal jailbreak detector that demonstrates clear state of the art performance; Agent Alignment Checks, a chain-of-thought auditor that inspects agent reasoning for prompt injection and goal misalignment, which, while still experimental, shows stronger efficacy at preventing indirect injections in general scenarios than previously proposed approaches; and CodeShield, an online static analysis engine that is both fast and extensible, aimed at preventing the generation of insecure or dangerous code by coding agents.
- **Scanners are customizable to any developer.** Easy-to-use customizable scanners make it possible for any developer who can write a regular expression or an LLM prompt to quickly update an agent's security guardrails.
- **Guardrails support system-level, use-case-specific policy enforcement.** The framework is designed to support system level, use case specific safety policy definition and enforcement.

## Entities mentioned

- [[Entities/Concept/autonomous-agents|Autonomous agents]] (Concept)
- [[Entities/Concept/chain-of-thought-2|chain of thought]] (Concept)
- [[Entities/Method/agent-alignment-checks|Agent Alignment Checks]] (Method)
- [[Entities/Method/prompt-injection|prompt-injection]] (Method)
- [[Entities/Tool/codeshield|CodeShield]] (Tool)
- [[Entities/Tool/customizable-scanners|customizable scanners]] (Tool)
- [[Entities/Tool/llamafirewall|LlamaFirewall]] (Tool)
- [[Entities/Tool/promptguard-2|PromptGuard 2]] (Tool)
