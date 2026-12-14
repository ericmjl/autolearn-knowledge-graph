---
type: "source-note"
title: "Notes on: VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks"
raw: "veriharness-scaling-agentic-verification-for-long-horizon-tasks"
url: "https://www.alphaxiv.org/abs/2610.00972"
created_at: "2026-12-14T10:03:42Z"
updated_at: "2026-12-14T10:03:42Z"
---

# Notes on: VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks

- Source: [[veriharness-scaling-agentic-verification-for-long-horizon-tasks]]
- Link: <https://www.alphaxiv.org/abs/2610.00972>

## What it says

VeriHarness turns the generator's own model into an agentic verifier for long-horizon tasks. A claim-level analysis over ten-rollout pools from Claude Opus 4.8 on APEX-Agents found that 34% of 917 consensus claims were wrong and that the most frequent candidate in disputed claims was correct in only 47% of cases, even though a correct candidate appeared in 74%. The authors give the same model a verification workspace, evidence tools, and reusable skills; a disagreement resolver checks competing claims against environment evidence and a consensus challenger proposes ways shared claims could be wrong, with a fresh-context reviewer selecting the base artifact and revising only with evidence. Across five long-horizon workspace benchmarks and two frontier models, selection beat LLM-as-a-Verifier and an agentic verifier with the same tools but without the protocol; a revision pass added 6.2 points with Gemini 3.5 Flash and 6.4 points with Claude Opus 4.8 over a single rollout.

## Claims drawn from this source

- **Consensus conceals errors.** In ten-rollout Claude Opus 4.8 APEX-Agents pools, 34% of 917 consensus claims were judged incorrect by rubric grades, while a correct candidate appeared in 74% of 775 disputed claims but the most frequent value was correct in only 47%.
- **Disagreement exposes alternatives.** The authors treat disagreement as a signal worth checking: the workspace exposes candidate artifacts, final states, action traces, task inputs and environmental files, and tools let the verifier trace sources, recompute quantities, inspect metadata and run code.
- **The same model verifies with a workspace and skills.** VeriHarness gives the LLM the generator uses a workspace, evidence tools and reusable verification skills; a disagreement resolver checks competing claims and a consensus challenger proposes how unanimous values, interpretations or omissions could be wrong, then tests against the environment.
- **Workspace access alone is not enough.** With Gemini 3.5 Flash, VeriHarness selection scores 51.6 on the five-benchmark average versus 49.5 for LLM-as-a-Verifier, 49.4 for an agentic verifier with the same workspace and evidence tools but not the protocol or skills, and 47.2 for a single rollout; on Workspace-Bench Lite, selection scores 62.0 versus 60.4.
- **Evidence-backed revision adds points.** Revision improves every model-benchmark setting, raising the unweighted average gain over a single rollout to 6.2 points with Gemini 3.5 Flash and 6.4 points with Claude Opus 4.8; Workspace-Bench Lite revision scores 65.4 against 60.4 for selection and 56.5 for a single rollout.
- **Skills self-improve from failure feedback.** The authors show that verification skills can self-improve from failure feedback, and they release approximately 26,000 rollouts across five benchmarks and both models, produced for over $100,000, to support future agentic verification research.
- **The harness returns checks, not a calibrated score.** At verification time, neither the grader nor the rubric is accessible; the verifier returns an artifact plus a record of checks, findings and unresolved issues, and it does not provide a calibrated scalar score or a guarantee of correctness.
