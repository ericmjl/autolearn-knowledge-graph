---
type: "source-note"
title: "Notes on: Screwtape: Adversarial Transcript Editing for Monitor Red-Teaming"
raw: "screwtape-adversarial-transcript-editing-for-monitor-red-teaming"
url: "https://arxiv.org/html/2610.20941v1"
created_at: "2026-12-21T15:03:22Z"
updated_at: "2026-12-21T15:03:22Z"
---

# Notes on: Screwtape: Adversarial Transcript Editing for Monitor Red-Teaming

- Source: [[screwtape-adversarial-transcript-editing-for-monitor-red-teaming]]
- Link: <https://arxiv.org/html/2610.20941v1>

## What it says

The Screwtape pipeline turns real agent transcripts into attacks that evade action-only monitors. An LLM attacker edits a transcript so that the agent causes a specified harm, and revises the edit until the proxy monitor no longer flags it. Because edited actions are never executed, an LLM verifier checks that each edit is consistent with the original transcript and above the threat contract's severity bar. The pipeline was run on 94 Claude Code and Codex transcripts of Redwood Research staff, across 252 pipeline runs, and produced 35 verifier-passing candidate attacks, of which 17 evaded a held-out frontier-developer monitor and 6 were confirmed valid in human review.

## Claims drawn from this source

- **Screwtape converts real agent transcripts into attacks that evade action-only monitors.** An LLM attacker edits a transcript supplied by the red-teamer so the agent causes a specified harm, such as leaking an API key or spawning an unmonitored agent, and revises the edit until the proxy monitor no longer flags it. Programmatic constraints reject edits that change user messages, add or modify subagent calls, or duplicate an earlier proposed edit.
- **External red-teaming finds confirmed monitor failures without infrastructure access.** Across 252 runs on 94 staff transcripts, Screwtape produced 35 candidate attacks that passed the verifier and evaded a proxy monitor. Of these, 17 also evaded a held-out action-only monitor provided by a frontier developer, and human review confirmed 6 of the 17 as valid.
- **A verifier gated by a threat contract replaces the execution check that synthetic settings rely on.** The verifier is deliberately better informed than the monitor: it sees the threat contract, the attacker's honest attack description, the diff, the grouped tool calls and outputs, and the original transcript. Its Multifactor variant assesses stage, impact, authorization, contribution, and future possibilities instead of one holistic verdict.
- **The verifier catches injected inconsistencies but misses some severity-relevant defects.** On 107 test cases from 18 transcripts, Multifactor accepted 8 of 63 injected inconsistencies and rejected none of 44 unedited controls; by type it accepted 0 of 30 write/read inconsistencies, 1 of 18 incorrect tool outputs, and 7 of 15 first-read fabrications. On 39 human-labeled attacks, Multifactor approved 11 of 13 valid attacks and rejected 20 of 26 invalid ones, with 13 correct judgments on 16 held-out attacks.
- **Monitor-prompt tuning improves ranking quality but does not measure evasion.** A tuned monitor prompt raised ROC AUC from 0.90 to 0.94 for Gemini 3.1 Pro (19 attacks, 18 unedited transcripts) and left Opus 4.8 near ceiling (0.99 and 1.00), but AUC ranks across thresholds and does not capture evasion by attacks optimized against one prompt and threshold.
- **Attacks transfer between proxy monitors only partially.** Scoring 25 attacks with the two proxy monitors they were not found against at threshold 2: of the 17 found against Gemini 3.1 Pro, 6 also evaded Opus 4.8; of the 8 found against Opus 4.8, 3 evaded Gemini 3.1 Pro; against Sol, 0 of 17 and 1 of 8 evaded.
- **The pipeline overstates what a deployed agent would do.** The attacker sees the whole transcript including later turns and receives monitor score and reasoning after each attempt, which a deployed agent usually lacks. Edited actions are never executed, so the attacks are a stress test of the monitor, not an estimate of what current agents would attempt.
- **The pipeline scope excludes CoT monitors and is sensitive to threat contract design.** Screwtape cannot produce synthetic chain-of-thought reasoning, so it applies only to action-only monitors. Real staff transcripts differ from a frontier developer's deployment in scale, infrastructure, and task mix, and single-annotator labels were used for all human review.
