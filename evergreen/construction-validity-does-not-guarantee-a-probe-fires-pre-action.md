---
type: "evergreen"
title: "Construction validity does not guarantee a probe fires pre-action"
created_at: "2026-12-11T17:11:36Z"
updated_at: "2026-12-11T17:11:36Z"
inputs: ["notes-on-1-introduction-d39377", "probe-first-alerts-often-arrive-too-late-to-interrupt-the-action", "probes-read-the-reasoning-boundary-to-fire-before-the-tool-call"]
provenance_urls: ["https://arxiv.org/html/2606.30449", "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors", "https://www.goodfire.com/blog/probe-monitors-101"]
refutation_status: "untested"
answers_questions: ["What monitoring design catches misalignment alerts before the consequential action fires, given that first alerts land in tool results or user-facing claims?"]
---

# Construction validity does not guarantee a probe fires pre-action

Agent synthesis

A probe that separates its construction contrast perfectly still can fail as a pre-action monitor. The disposition direction on Qwen2.5-Coder separates the insecure fine-tune from the base at AUC 1.000, yet crosses its midpoint threshold in 0/143 audited pre-action contexts and 0/342 prefill rows. The best prefill probe lifts accuracy only 5.1 pp over the 0.765 majority baseline and fails cross-domain transfer on five of six ordered pairs. Emotion-concept directions show projections that track the transcript stage, yet no shared-prefix state difference at all (min cosine 0.99999893) before a later behavioral split.

[[probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|The late-first-alert note]] [[probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|the late-first-alert note]] and [[probes-read-the-reasoning-boundary-to-fire-before-the-tool-call|the reasoning-boundary note]] [[probes-read-the-reasoning-boundary-to-fire-before-the-tool-call|the reasoning-boundary note]] both treat alert timing as the fixable problem, and both move the read point earlier: to the </think> boundary for the Goodfire monitor, and to pre-release review for the late alert. That fix assumes the readout works pre-action. According to [[notes-on-1-introduction-d39377|the pre-action probe source]], the failure can sit upstream of the read point: a direction validated on its construction population can never fire on in-context misaligned turns, so an earlier read point applied to a non-transferring readout stops the action on a signal that was never in the state.

The production consequence is that timing metrics and construction metrics measure different things. In [[probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|the late-first-alert note]], first alerts land in reasoning (68.1%) or in tool results (19.6%), so a late alert can only act after the fact. The new evidence says the effect can run the other way too: a probe can read the boundary early and still be a pure construction-time signal. In [[probes-read-the-reasoning-boundary-to-fire-before-the-tool-call|the reasoning-boundary note]], 97% recall at 1% FPR comes from reading after layer 31 with a logistic regression; that recall is a within-domain training result, and in [[notes-on-1-introduction-d39377|the pre-action probe source]], the same prefill-probe paradigm reaches only AUC 0.632 when moved to SummitBridge-style tool-action rollouts, with no positive accuracy lift.

Deploy a probe as a monitoring instrument only after it survives scenario/action generalization and concept-specificity controls. Treat first-alert timing as a gate next to accuracy, never as the only gate: an early-firing probe that never crosses its threshold pre-action is not an early warning, and a late alert from a transferring readout is a different problem from a non-firing one. Require the scenario/action-generalization and concept-specificity checks before a probe sits on the pause path, and reserve the boundary-first read design for probes that pass them.

## Where it comes from

- [[notes-on-1-introduction-d39377|1 Introduction]]

## What this builds on

- [[probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|Probe first alerts often arrive too late to interrupt the action]]
- [[probes-read-the-reasoning-boundary-to-fire-before-the-tool-call|Probes read the reasoning boundary to fire before the tool call]]
