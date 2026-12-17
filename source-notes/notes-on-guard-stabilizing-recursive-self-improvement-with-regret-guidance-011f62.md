---
type: "source-note"
title: "Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance"
raw: "guard-stabilizing-recursive-self-improvement-with-regret-guidance-011f62"
url: "https://www.alphaxiv.org/abs/2611.23476"
created_at: "2026-12-17T23:03:31Z"
updated_at: "2026-12-17T23:03:31Z"
---

# Notes on: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance

- Source: [[guard-stabilizing-recursive-self-improvement-with-regret-guidance-011f62]]
- Link: <https://www.alphaxiv.org/abs/2611.23476>

## What it says

GUARD is a closed-loop framework for reference-free continual harness evolution: the agent's editable harness (prompts, skills, tool rules, memory) around a frozen model is updated from experience without weight updates. Each task is decomposed into pre-execution self-checks; after execution, sandbox facts and semantic requirements are checked by judgment layers, and an analysis step splits regressions from unsolved gaps. Proposals generate at least two candidate playbooks from a shared seed, scored on the same tasks with critic-free group-relative fitness, and a Soft-HURT gate promotes a winner only when its gains exceed its regressions on the gated buffer. The gate is a self-review guarantee, not a held-out accuracy guarantee: robustness on held-out tasks is only evaluated empirically.

## Claims drawn from this source

- **Each task decomposes into pre-execution atomic self-checks.** Before the solver acts, a reviewer turns the task prompt and visible tool and schema information into a fixed checklist of atomic yes/no requirements.
- **Checks are judgments, not hidden answer keys.** After execution, one layer checks verifiable sandbox facts such as valid identifiers or clean execution; another judges semantic requirements using the prompt, output, and trace.
- **Regressions get priority over unsolved gaps.** The analysis step compares current and preceding checklist results, distinguishes regressions from unsolved gaps and mastered checks, gives fresh regressions priority, and pins criteria that stay mastered.
- **Selection uses critic-free group-relative fitness.** Proposal creates at least two candidate playbooks from a shared seed, scores them on the same tasks, and contrasts the strongest and weakest to improve later proposal prompts - not a gradient update or learned value critic.
- **Soft-HURT promotes only when gains exceed regressions.** The gate promotes the winner only if its gains exceed its measured hurt; otherwise the incumbent stays and the rejection is logged.
- **The gate guarantees the gated buffer, not held-out accuracy.** Reference-free means no held-out answers, hidden verifiers, or official rubrics; the guarantee covers the self-review score on the task buffer used to gate an update, not every task individually and not held-out accuracy.
- **Removing the gate costs macro accuracy on EvoHarnessBench.** In a five-domain EvoHarnessBench study (236 test tasks, teacher-student), removing Soft-HURT dropped macro accuracy from 66.46% to 56.11% and regressed three of five domains, versus none for full GUARD against the no-evolve baseline.
- **GUARD held stream-mean accuracy across drift transitions.** On Drift Gauntlet with one frozen Gemini 4 model and four streams (workflow, topic, domain, compound drift) across 12 block transitions, final mean accuracy was 73.22% for GUARD versus 69.92% for the no-evolve agent, with no stream-mean drops and zero measured post-block forgetting, while every evolving baseline had at least three drops.
- **GUARD cuts deployment token usage on the Calendar track.** On the hosted EvoHarnessBench Calendar track, GUARD reached 80.80% accuracy on 43 test tasks versus 71.91% for the no-evolve baseline, using 59,651 tokens per task versus 131,032, with a single promoted update (Stage-v1) and abstention at Stages v2-v3.
