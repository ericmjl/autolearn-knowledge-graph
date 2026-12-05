---
type: "evergreen"
title: "Per-agent calibration needs a real-time final-layer guardrail monitor"
created_at: "2026-12-05T20:07:01Z"
updated_at: "2026-12-05T20:07:01Z"
inputs: ["notes-on-llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents", "per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production"]
provenance_urls: ["https://arxiv.org/abs/2505.03574", "https://www.uber.com/re/en/blog/securing-ai-agents/", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["On what triggers should per-agent guardrail calibration re-run, and how do teams detect that a guardrail bar has drifted as agent behavior, traffic, or threat models change?"]
created: "2026-12-05T20:07:01Z"
date: "2026-12-05"
---
Agent synthesis

A guardrail bar set per agent is only as good as the layer that enforces it on every call. According to the per-agent calibration note, shadow mode, replay, and continuous feedback measure false blocks and false allows against real agent behavior, persona, intent, and constraints, so the bar is risk-calibrated per agent instead of one static threshold. According to the LlamaFirewall source, fine-tuning and chatbot-focused guardrails leave an autonomous agent exposed to prompt injection, agent misalignment, and insecure code; no deterministic solution exists; and a real-time monitor is needed as the final layer of defense for system-level, use-case-specific policy enforcement. Its three guardrails map onto the three failure modes: PromptGuard 2 catches universal jailbreaks, Agent Alignment Checks audits the agent's own chain of thought for goal misalignment, and CodeShield runs online static analysis to stop insecure code from coding agents.

The two inputs complement each other rather than duplicate each other. Calibration can only move the bar offline, on replay; it has no runtime eyes of its own. The monitor sees every call but has no notion of per-agent intent, so it would either over-block a low-risk agent or under-block a high-risk one. Wired together, the calibration loop sets the bar and the monitor is the enforcement, and a drift block in production feeds the next calibration round.

That loop is the unmapped piece: a bar with no runtime monitor is a number on a page, and a monitor with no per-agent calibration is a guess. Run shadow mode and replay to set the bar, keep PromptGuard 2, Agent Alignment Checks, and CodeShield in the hot path with regex or LLM-prompt scanners, then fold runtime blocks back into recalibration (see: per-agent calibration, not static thresholds, tunes guardrails in production).

## Where it comes from

- [[notes-on-llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents|LlamaFirewall: An open source guardrail system for building secure AI agents]]

## What this builds on

- [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|Per-agent calibration, not static thresholds, tunes guardrails in production]]

## Entities mentioned

- [[Entities/Concept/chain-of-thought-2|chain of thought]] (Concept)
- [[Entities/Concept/per-agent-calibration|per-agent calibration]] (Concept)
- [[Entities/Concept/runtime-monitor|runtime monitor]] (Concept)
- [[Entities/Concept/shadow-mode|shadow mode]] (Concept)
- [[Entities/Method/agent-alignment-checks|Agent Alignment Checks]] (Method)
- [[Entities/Method/continuous-feedback|continuous feedback]] (Method)
- [[Entities/Method/online-static-analysis|online static analysis]] (Method)
- [[Entities/Method/regex-or-llm-prompt-scanners|regex or LLM-prompt scanners]] (Method)
- [[Entities/Method/replay|replay]] (Method)
- [[Entities/Tool/codeshield|CodeShield]] (Tool)
- [[Entities/Tool/llamafirewall|LlamaFirewall]] (Tool)
- [[Entities/Tool/promptguard-2|PromptGuard 2]] (Tool)
