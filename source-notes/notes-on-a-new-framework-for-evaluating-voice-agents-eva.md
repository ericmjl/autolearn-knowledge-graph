---
type: "source-note"
title: "Notes on: A New Framework for Evaluating Voice Agents (EVA)"
raw: "a-new-framework-for-evaluating-voice-agents-eva"
url: "https://huggingface.co/blog/ServiceNow-AI/eva"
created_at: "2027-01-01T19:01:10Z"
updated_at: "2027-01-01T19:01:10Z"
---

# Notes on: A New Framework for Evaluating Voice Agents (EVA)

- Source: [[a-new-framework-for-evaluating-voice-agents-eva]]
- Link: <https://huggingface.co/blog/ServiceNow-AI/eva>

## What it says

EVA is a bot-to-bot end-to-end evaluation framework for conversational voice agents that jointly scores task accuracy (EVA-A) and conversational experience (EVA-X), using a realistic multi-turn audio architecture. It reports pass@k and pass^k across three trials per scenario, and found a consistent accuracy-experience tradeoff across 20 cascade and audio-native systems, with a substantial gap between pass@3 and pass^3.

## Claims drawn from this source

- **EVA scores accuracy and experience jointly.** EVA evaluates complete multi-turn spoken conversations over live audio with a user simulator playing the caller, a voice agent built in Pipecat, a deterministic tool executor, and validators that require each conversation to be complete before evaluation. It produces two high-level scores, EVA-A and EVA-X, and is the first framework to jointly score task success and conversational experience.
- **EVA-A measures three accuracy dimensions.** Task Completion checks whether the expected end state of the scenario database matches the actual end state; Faithfulness (LLM-as-judge) checks whether responses were grounded in instructions, policies, user inputs, and tool results; Speech Fidelity (LALM-as-judge) checks the quality of the agent's own spoken output, especially confirmation codes, flight numbers, and dollar amounts.
- **EVA-X measures conciseness, progression, and turn-taking.** Conciseness measures whether responses were appropriately brief for spoken delivery (phone users cannot skim), Conversation Progression measures whether the agent retained context and drove the conversation forward without stalling, and Turn-Taking measures whether the agent spoke at the right time, neither interrupting nor introducing excessive silence.
- **Accuracy and experience trade off.** Across 20 systems, agents that perform well on task completion tend to deliver worse user experiences, and vice versa, a tradeoff invisible to benchmarks that score only task completion. No single configuration dominates both axes.
- **pass@3 and pass^3 differ substantially.** EVA reports pass@k (at least one of k runs succeeds) and pass^k (all k runs succeed) with three trials per scenario (k=3). The gap between pass@3 and pass^3 is substantial across all configurations; even agents that can complete a task often cannot do so consistently.
- **Named-entity transcription is a dominant failure mode.** A single misheard character can cascade into an authentication failure and a full conversation breakdown, and rebooking a flight while preserving ancillary services (seats, baggage) is the dominant complexity breaker across all configurations.
- **Judge validation and data limits stay open.** LLM-as-judge models carry inherent biases and can favor certain response styles; alignment on labeled datasets does not eliminate systematic bias, and task completion is scored binary, understating graceful failures. The initial release covers 50 English airline scenarios with 15 tools, so results may not generalize.
