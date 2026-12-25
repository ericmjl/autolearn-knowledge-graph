---
type: "evergreen"
title: "Convergence and real-scenario replay gate judge re-audits, not calendars"
created_at: "2026-12-25T21:15:34Z"
updated_at: "2026-12-25T21:15:34Z"
inputs: ["notes-on-neo-autonomous-ml-engineer", "frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest"]
provenance_urls: ["https://heyneo.com/blog/assert-drift", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://metix.ai/research/agent-performance-drift"]
refutation_status: "untested"
answers_questions: ["What triggers judge drift re-audits in practice, and how do behavioral snapshot snapshots diff in CI?"]
---

# Convergence and real-scenario replay gate judge re-audits, not calendars

Agent synthesis

Judge re-audits belong to events, not dates: the loop that fires them converges on the drift signal itself, and the runtime that runs it replays on real scenarios before anything promotes. According to [[notes-on-neo-autonomous-ml-engineer|the Neo source]], the closed-loop optimizer writes prompts and reads failure summaries while a target LLM runs batches against synthetic data, and a JSON ledger tracks every iteration until scores converge; when convergence lands, the winning run replays on real scenarios with sweeps and failure-mode hardening before it promotes to staging. According to [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|the trigger-based re-audit note]], drift is structural and multi-layered, so a judge missed by any calendar keeps emitting confident scores; re-audit on judge or simulator change, candidate-pool shift, near-equal candidate set, behavioral-snapshot divergence, or SPC departure, and diff behavioral snapshots by distribution, not by pass/fail. The two mechanisms share one shape: the ledger's convergence trigger is the runtime version of the re-audit trigger, and the real-scenario replay with sweeps is the runtime version of the snapshot diff. Neither survives a calendar.

Keep one discipline on both sides. Version prompts, model, tool-schema, and judge together; fire the loop on drift rather than on a date; replay on real scenarios with sweeps and harden failure modes before staging promotion; and keep a human-adjudicated golden set as the absolute reference when everything else moves. The convergence ledger and the replay loop travel together; the audit discipline and the distribution diff come from the same event-driven rule. A team that runs only one misses either the gate or the audit trail.

## Where it comes from

- [[notes-on-neo-autonomous-ml-engineer|Neo — Autonomous ML Engineer]]

## What this builds on

- [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Trigger-based re-audits, not calendar re-checks, keep judges honest]]
