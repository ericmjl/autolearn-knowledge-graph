---
type: "source-note"
title: "Notes on: GUARD Explained: Improve Agent Harnesses Without Hiding Regressions"
raw: "guard-explained-improve-agent-harnesses-without-hiding-regressions"
url: "https://fdeinterviews.com/blog/guard-regret-guided-agent-harness-improvement"
created_at: "2026-12-28T20:04:01Z"
updated_at: "2026-12-28T20:04:01Z"
---

# Notes on: GUARD Explained: Improve Agent Harnesses Without Hiding Regressions

- Source: [[guard-explained-improve-agent-harnesses-without-hiding-regressions]]
- Link: <https://fdeinterviews.com/blog/guard-regret-guided-agent-harness-improvement>

## What it says

A practical reading of Google's GUARD paper (Stabilizing Recursive Self-Improvement with Regret Guidance): it explains how a frozen base model evolves its harness through pre-execution checks, directional regret, parallel candidate pooling and a Soft-HURT promotion gate, and adds a deployment recommendation to keep forbidden actions in independent release gates and to hold acceptance cases outside proposal and selection.

## Claims drawn from this source

- **A list of current failures cannot express a new regression.** Current failures cannot say the difference between lost behavior and persistent gaps; GUARD compares criterion obedience across versions, adding the current gap to the positive drop from earlier obedience, so a pass-to-fail transition gets priority 2, a persistent failure 1 and a currently passed criterion 0 (fractional with repeated observations).
- **Checks are derived before the solver starts.** Atomic task checks come from the prompt and visible tool declarations before execution; execution checks use the sandbox and trace, semantic checks require model judgments; candidate strategies produce revised playbooks whose outcomes are compared, and a selected candidate faces the promotion gate. Rejected edits leave a bounded record for subsequent rounds.
- **Soft-HURT promotes only when gains exceed induced hurt.** The core rule computes the mean candidate-minus-incumbent score, then the total losses on tasks classified as hurt divided by the entire task count, and promotes only when the first quantity strictly exceeds the second. The parameterized version also applies a noise floor, a hurt-task budget and a margin.
- **A pass-to-fail regression can hide behind a net gain.** In the worked example a candidate reaches gain 10.0 against hurt 5.0, so it clears the gate while making task one worse; the core score rule alone would accept a harmful change, so an authorization failure needs a separate invariant that rejects it before the optimization criterion is applied.
- **Final acceptance cases must stay outside proposal and selection.** If acceptance outcomes guide another edit, they have become development evidence and need an untouched replacement for the final check; the support-agent decision is to reject the revised playbook, diagnose the recipient regression, restrict the attachment repair to the intended action, and rerun both affected and protected cases.
- **The gate is scoped to its buffer, not to a held-out distribution.** On Drift Gauntlet GUARD reaches a four-stream final macro-average of 73.22% versus 69.92% for the non-evolving control, a reported 3.30-point gain, with zero block drops and zero forgetting; the protocol includes 12 blocks and 360 adaptation plus 360 held-out test rollouts per arm. Theoretical guarantees are limited to the self-review objective on gated task buffers, and correlated judge mistakes do not become independent evidence.
- **Deployment reports need separate cost accounting.** Retain task-level outcomes, confidence in the check itself, adaptation cost and the final held-out result; token savings during deployment must be reported separately from the cost of finding the accepted playbook.
- **Rejected edits need a stored rejection record.** Rejected edits should be stored with the evidence that rejected them, otherwise the next round can spend its budget rediscovering an attractive but harmful rule; combining the edit-history ledger with the regret-guided gate is an original proposal that needs its own evaluation.
