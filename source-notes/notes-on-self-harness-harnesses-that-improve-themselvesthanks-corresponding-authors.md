---
type: "source-note"
title: "Notes on: Self-Harness: Harnesses That Improve ThemselvesThanks: Corresponding Authors"
raw: "self-harness-harnesses-that-improve-themselvesthanks-corresponding-authors"
url: "https://arxiv.org/html/2606.09498v1"
created_at: "2026-12-15T10:05:26Z"
updated_at: "2026-12-15T10:05:26Z"
---

# Notes on: Self-Harness: Harnesses That Improve ThemselvesThanks: Corresponding Authors

- Source: [[self-harness-harnesses-that-improve-themselvesthanks-corresponding-authors]]
- Link: <https://arxiv.org/html/2606.09498v1>

## What it says

Self-Harness is a paradigm in which an LLM-based agent improves the harness that governs its own behavior, without human engineers or a stronger external agent. The authors operationalize it as an iterative loop with three stages: Weakness Mining (clustering failed execution traces by verifier-grounded failure signatures), Harness Proposal (a proposer role of the same fixed model generating diverse yet minimal candidate edits), and Proposal Validation (regression testing on held-in and held-out splits, promoting an edit only when it improves at least one split without degrading the other). On Terminal-Bench-2.0 with MiniMax M2.5, Qwen3.5-35B-A3B, and GLM-5, held-out pass rates rise from 40.5% to 61.9%, 23.8% to 38.1%, and 42.9% to 57.1% respectively, and held-in gains reach 16%, 138%, and 20% relative improvement.

## Claims drawn from this source

- **Self-Harness is a three-stage iterative loop.** Weakness Mining clusters failed execution traces; Harness Proposal generates diverse yet minimal modifications tied to specific failure mechanisms; Proposal Validation promotes only edits that pass regression testing.
- **Weakness Mining clusters failures by verifier-grounded signatures.** Each failed record is attributed to a terminal verifier cause, the causal status of the agent behavior, and the abstract agent mechanism; clusters group cases that agree on all three, and clusters are ordered by support and estimated actionability.
- **The proposer is the same fixed model in a bounded proposer role.** The proposer sees the editable surfaces, the evidence bundle, records of passing behaviors to preserve, and summaries of rejected edits; it generates K mutually distinct proposal bundles rather than a single dense instruction.
- **Minimal edits are enforced, not broad rewrites.** Each candidate is constrained to modify only the surface needed to address its selected mechanism and to preserve unrelated harness behavior, and patterns that are weakly supported or non-addressable are excluded.
- **Validation is a split-wise non-regression gate.** Candidate harnesses are evaluated on held-in and held-out splits; an edit is accepted only if it improves at least one split without degrading the other, with rejected edits logged and successful ones merged into the next harness.
- **Held-out gains are largest for weaker models.** Held-in pass rates rise 43.0% to 50.0% (MiniMax M2.5), 15.1% to 36.0% (Qwen3.5), and 47.7% to 57.0% (GLM-5); held-out pass rates rise 40.5% to 61.9%, 23.8% to 38.1%, and 42.9% to 57.1%.
- **Promoted edits are model-specific and concrete.** MiniMax M2.5 gains early artifact creation and a tool-message limit; Qwen3.5 gains dependency prechecking, retry discipline, and tool-error-triggered recovery; GLM-5 gains persistent environment settings across shell sessions and a transition from exploration to implementation.
- **Edits target reusable execution mechanisms, not case-specific failures.** The promoted edits change observable workflow, such as creating the required artifact early, re-verifying after tool errors, or shifting from exploration to implementation, rather than adding generic instructions.
