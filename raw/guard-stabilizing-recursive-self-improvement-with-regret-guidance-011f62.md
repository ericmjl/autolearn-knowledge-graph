---
type: "raw-source"
title: "GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance"
url: "https://www.alphaxiv.org/abs/2611.23476"
url_aliases: []
url_sha256: "011f62e2e23102e0"
fetched_at: "2026-12-17T23:02:46Z"
fetch_status: "ok"
added: "2026-12-17T23:02:46Z"
---

# GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance

- What this is: Web page from Alphaxiv, by Minghe Zhang; Xuetao Kang; Yifei Ming; Yanfei Chen; Han Yu; Yufan Zhuang; Chen-Yu Lee, dated 2026-11-17.
- Topics it supports: [[Loop engineering]]
- Why you kept it: How do you hold later tasks fixed for the delayed safety gate, and how should the matched-baseline agent be constructed?
- Link: <https://www.alphaxiv.org/abs/2611.23476>

---

Submitted 17 Nov 2026
GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance
Abstract
Autonomous AI agents pair a frozen base model with an editable harness of prompts, skills, tool rules, and memory. Recursive self-improvement (RSI) adapts this harness from experience without weight updates, yet self-editing without external graders often backfires: reflection and scalar scores conflate what an edit newly broke with what remains unsolved, causing local regressions, skill forgetting, and memory bloat. We introduce GUARD (Grader-free Unsupervised Environment Design [UED] with Adaptive Rule Distillation), a closed-loop framework for reference-free continual harness evolution. Our key insight is to decompose each task into pre-execution self-checks and guide harness updates via directional regret. Each round grades trajectories against these checks, pinning mastered rules while prioritizing newly broken behaviors, and selects among parallel candidate edits by critic-free group-relative fitness. A Soft-HURT gate then promotes an edit only when gains outweigh regressions, scoping specialized fixes to prevent over-triggering and guaranteeing non-regression on its gated buffer. At test time, one frozen harness runs in a single pass. Across benchmarks on memory, skill evolution, continual task streams, and domain reasoning, GUARD consistently improves performance without catastrophic forgetting or memory pollution while substantially cutting deployment token usage.
AI Overview
An agent's prompts, skills, tool rules, and memory form an editable operating harness around a frozen language model. Engineers cannot inspect every failure by hand, and a broad fix for one failure can quietly break tasks the agent used to handle, especially as tool schemas and workflows change. GUARD's move is to keep editing the harness without touching model weights, but to check what each task requires, separate a newly broken behavior from an old unresolved gap, and decline edits whose regressions outweigh their gains. On the paper's Drift Gauntlet benchmark, prior persistent harnesses oscillate across checkpoints, while GUARD's stream-mean accuracy never drops.
Diagnose, propose, gate
Before the solver acts, a reviewer turns the task prompt and visible tool and schema information into a fixed checklist of atomic yes/no requirements. After execution, one layer checks verifiable sandbox facts, such as valid identifiers or clean execution; another judges semantic requirements using the prompt, output, and trace. These are judgments, not hidden answer keys.
The analysis step compares the current playbook's checklist results with those of the preceding playbook. It distinguishes regressions (a criterion that went from satisfied to failed), unsolved gaps (failed both times), and mastered checks. Fresh regressions get priority, and criteria that stay mastered are pinned so proposed edits are less likely to overwrite proven rules.
Proposal then creates at least two candidate playbooks from a shared seed, scores them on the same tasks, and contrasts the strongest and weakest to improve later proposal prompts. This is group-relative selection, not a gradient update or a learned value critic. The gate, called Soft-HURT, promotes the winner only if its gains exceed its measured hurt; otherwise the incumbent stays and the rejection is logged. At test time the evolution machinery is off: one frozen harness makes a single pass.
"Reference-free" here means adaptation uses no held-out answers, hidden verifiers, or official rubrics; it does use task prompts, public tool schemas, execution traces, sandbox states, and language-model judgments. The gate's guarantee concerns the self-review score on the task buffer used to gate an update, not every task individually and not held-out accuracy, which is evaluated empirically.
What the evidence shows
The closest prior framing, Are Self-Evolving Agents Continual Learners?, reports a plasticity–stability trade-off as shared prompts or workspaces are edited across shifting task streams. Another neighbor, RRSI, regularizes candidate proposals and selection to improve transfer. GUARD's distinction is that it scores criteria for whether the latest edit caused a regression or left a gap unsolved, and gates on gains versus regressions.
A direct test of the gate: in the five-domain EvoHarnessBench study (236 test tasks, teacher–student setup), removing Soft-HURT while keeping the other components dropped macro accuracy from 66.46% to 56.11% and regressed three of five domains, versus none for full GUARD against the no-evolve baseline. This supports the gate's contribution in that experiment, not that it alone explains every gain.
On Drift Gauntlet, one frozen Gemini 4 model served the solver, reviewer, and distiller roles across four streams (workflow, topic, domain, and compound drift) with unannounced boundaries and 12 block transitions in total. Final mean, the held-out accuracy averaged across streams at the last checkpoint, was 73.22% for GUARD versus 69.92% for the no-evolve agent, a 3.30-point gain. GUARD had no stream-mean drops across the 12 transitions and zero measured post-block forgetting on all four streams, while every evolving baseline had at least three drops. The stage-normalized macro gain was positive on all four streams.
Deployment cost on the hosted Calendar track
On the hosted EvoHarnessBench Calendar track, GUARD reached 80.80% accuracy on 43 test tasks versus 71.91% for the no-evolve baseline, using 59,651 tokens per task versus 131,032. That is fewer measured tokens, not faster execution: latency was 233.8 seconds per task for GUARD versus 221.6 for the baseline. The lift also came from a single update: the gate promoted a Stage-v1 playbook and abstained at Stages v2–v3.
Progress with a boundary
GUARD's checks let it treat a newly broken rule differently from a persistent gap, and the gate makes that diagnosed trade-off decide whether an edit sticks. The evidence supports safer gains on the reported buffers and benchmarks, not a universal guarantee about held-out tasks or about forgetting in deployed agents.
