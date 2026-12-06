---
title: "Codex"
---

Codex is a coding-agent harness that abstracts across behavioral history, evaluated on benchmarks such as Terminal-Bench-2 and Harness-Bench.

**Type:** Tool  
**Mentioned in:** 12 notes

## Notes that mention it

- [[Evergreen Notes/audit-records-must-live-outside-the-agent-s-boundary|Audit records must live outside the agent's boundary]] — "a planted skill file induced deletion in most Codex trials"
- [[Evergreen Notes/compaction-summaries-recycle-instructions-into-trusted-state|Compaction summaries recycle instructions into trusted state]] — "Claude Code, Codex, and OpenCode send their own summaries the same way."
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "AHE beats human-designed harnesses (OpenCode, Terminus-2, Codex) on Terminal-Bench-2 except in the Hard tier"
- [[Source Notes/notes-on-compaction-laundering-provenance-destruction-in-context-compacting-coding-agents|Notes on: Compaction Laundering: Provenance Destruction in Context-Compacting Coding Agents]] — "four role-typed harnesses (Codex, Gemini CLI, Qwen Code, Continue)"
- [[Source Notes/notes-on-from-approval-to-abuse-privilege-escalation-attacks-on-harness-protected-coding-agents|Notes on: From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents]] — "Codex abstracts across behavioral history"
- [[Source Notes/notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Notes on: Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows]] — "OpenCode exceeds Codex by 13.5 points in full-credit attainment with GLM-5.3."
- [[Source Notes/notes-on-ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents|Notes on: LEDGER: Claim-to-Evidence Trace Graphs for Auditing LLM Agents]] — "Trace Records come from deterministic transcript parsing and hook-event logs (Codex SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PermissionRequest, Stop)."
- [[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]] — "agentic tools like Codex let users switch models mid-session"
- [[Source Notes/notes-on-when-the-ai-agent-can-edit-the-evidence-workos|Notes on: When the AI agent can edit the evidence — WorkOS]] — "In the Codex experiments the session kept working after its JSONL file was deleted, and none of the later activity showed up in a new trace file."
- [[Source Notes/notes-on-where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Notes on: Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories]] — "generic auditing frameworks such as Codex and Claude Code"
- [[Evergreen Notes/probe-flags-trigger-pauses-and-escalations-in-production-not-just-logs|Probe flags trigger pauses and escalations in production, not just logs]] — "False alarms force paging to coarse business-hours windows (frontier RL excepted) and disable paging for internal Codex traffic"
- [[Evergreen Notes/reusable-allow-rules-widen-authority-beyond-the-approved-task|Reusable allow-rules widen authority beyond the approved task]] — "Codex and Claude Code generalize that rule along different axes"

## Relations

- contrasts with [[Entities/Tool/claude-code|Claude Code]] — "Codex abstracts across behavioral history (heterogeneous wget invocations collapse into a tool-wide "wget" rule while an isolated download keeps a rigid boundary); Claude Code abstracts over static command syntax" ([[Source Notes/notes-on-from-approval-to-abuse-privilege-escalation-attacks-on-harness-protected-coding-agents|Notes on: From Approval to Abuse: Privilege Escalation Attacks on Harness-Protected Coding Agents]])
- contrasts with [[Entities/Tool/claude-code|Claude Code]] — "Codex and Claude Code generalize that rule along different axes" ([[Evergreen Notes/reusable-allow-rules-widen-authority-beyond-the-approved-task|Reusable allow-rules widen authority beyond the approved task]])
- depends on [[Entities/Method/compaction|Compaction]] — "Compaction's portability across models exists so agentic tools like Codex let users switch models mid-session" ([[Source Notes/notes-on-openai-s-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed|Notes on: OpenAI’s August fix for theft of reasoning traces was quickly bypassed]])
- contrasts with [[Entities/Tool/claude-code|Claude Code]] — "Harness behavior diverged after deletion: Claude Code and Antigravity recreated the file, and Codex kept working with no record of later activity." ([[Evergreen Notes/audit-records-must-live-outside-the-agent-s-boundary|Audit records must live outside the agent's boundary]])
- contrasts with [[Entities/Metric/pi|pi]] — "Across five flattening harnesses (pi, opencode, Cline, Aider, OpenHands) the forged approval launders 87-100% of the time up to a ~908,000-token window, while four role-typed harnesses (Codex, Gemini CLI, Qwen Code, Continue) launder 0%." ([[Source Notes/notes-on-compaction-laundering-provenance-destruction-in-context-compacting-coding-agents|Notes on: Compaction Laundering: Provenance Destruction in Context-Compacting Coding Agents]])
- improved on by [[Entities/Concept/drift|drift]] — "DRIFT outperforms bare full-context prompting and generic auditing frameworks such as Codex and Claude Code across backbone models and across easy and hard splits" ([[Source Notes/notes-on-where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Notes on: Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories]])
- improved on by [[Entities/Tool/opencode|OpenCode]] — "OpenCode exceeds Codex by 13.5 points in full-credit attainment with GLM-5.3." ([[Source Notes/notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Notes on: Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
