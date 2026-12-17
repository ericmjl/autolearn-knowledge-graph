---
type: "evergreen"
title: "Regret-guided gating turns harness selection into a non-regression decision"
created_at: "2026-11-26T04:03:51Z"
updated_at: "2026-12-17T23:14:51Z"
inputs: ["notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance-011f62"]
provenance_urls: ["https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://www.alphaxiv.org/abs/2611.23476"]
refutation_status: "untested"
answers_questions: ["How does the judge-vs-oracle selection regret in harness evolution (50.0% judge vs 64.0%/70.0% oracle) translate into a concrete selection method?", "How do you hold later tasks fixed for the delayed safety gate without leaking training context, and how should the matched-baseline agent be constructed?"]
links: [{"to": "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "rel": "extends", "why": "Note A builds on Note B's held-out-oracle/dense-trace framing and adds a concrete regret-guided gating mechanism and results."}]
---

# Regret-guided gating turns harness selection into a non-regression decision

Agent synthesis

A harness edit should be promoted on the self-review evidence it gates on, with the held-out check kept outside that gate. In [[notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance-011f62|the GUARD source]], each task decomposes into a pre-execution checklist of atomic yes/no predicates, and trajectories are graded by two layers: deterministic checks for sandbox facts such as valid identifiers or clean execution, plus a semantic judge weighing the prompt, output, and trace. No hidden answer keys enter the loop.
The analysis step compares current and preceding checklist results and splits the criteria into regressions, unsolved gaps, and mastered checks. A criterion that went from satisfied to failed is a regression and gets priority; a criterion failed both times stays unsolved; mastered criteria are pinned so proposed edits do not overwrite proven rules. Fresh regressions outrank gaps because a narrow fix aimed at the break protects the rule that worked before.
Proposal then creates at least two candidate playbooks from a shared seed, scores them on the same tasks, and selects by critic-free group-relative fitness, contrasting the strongest and weakest candidates to shape the next proposal. A Soft-HURT gate promotes the winner only when its gains exceed its measured hurt; otherwise the incumbent stays and the rejection is logged. The guarantee is scoped to the task buffer used to gate the update: no held-out answers, hidden verifiers, or official rubrics enter, so it is not a held-out accuracy guarantee.
The numbers carry the claim. A five-domain teacher-student setup with 236 test tasks recorded the gate's contribution: removing Soft-HURT dropped macro accuracy from 66.46% to 56.11% and regressed three of five domains, while full GUARD regressed none against the no-evolve baseline. On Drift Gauntlet, one frozen Gemini 4 model served four streams across 12 block transitions; GUARD reached 73.22% final mean accuracy versus 69.92% for the no-evolve agent, with zero stream-mean drops and zero post-block forgetting across all four streams while every evolving baseline dropped at least three times. On the hosted Calendar track, GUARD hit 80.80% on 43 test tasks against 71.91% for the baseline at 59,651 tokens per task versus 131,032.
The practical reading is what the gate does not pay: it pins what the harness already mastered, targets the rule a fresh regression broke, and leaves the held-out audit to an outside scorer such as the dense-trace judge in [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|the harness-evolution note]]. Build the Soft-HURT gate first, keep the oracle outside the selection loop, and never read the gated-buffer score as a held-out guarantee.

## Where it comes from

- [[notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance|GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]]
- [[notes-on-guard-stabilizing-recursive-self-improvement-with-regret-guidance-011f62|GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]]

## What this builds on

- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]

## How it relates

- Extends [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]: Note A builds on Note B's held-out-oracle/dense-trace framing and adds a concrete regret-guided gating mechanism and results.
