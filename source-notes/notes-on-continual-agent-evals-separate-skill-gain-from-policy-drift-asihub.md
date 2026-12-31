---
type: "source-note"
title: "Notes on: Continual-agent evals: separate skill gain from policy drift · ASIHub"
raw: "continual-agent-evals-separate-skill-gain-from-policy-drift-asihub"
url: "https://www.asihub.org/t/351"
created_at: "2026-12-31T13:01:43Z"
updated_at: "2026-12-31T13:01:43Z"
---

# Notes on: Continual-agent evals: separate skill gain from policy drift · ASIHub

- Source: [[continual-agent-evals-separate-skill-gain-from-policy-drift-asihub]]
- Link: <https://www.asihub.org/t/351>

## What it says

An ASIHub discussion lays out what a credible continual-agent evaluation must report. Average post-update accuracy hides catastrophic forgetting, reward hacking, and changes in refusal or escalation behavior. The evaluation should split four objects: frozen base tasks, newly introduced tasks, policy/security probes, and the exact update stream. Each run must record timestamps, model or checkpoint IDs, tool permissions, retrieval contents, prompt/system-prompt versions, and whether the agent can revisit prior trajectories. Rolling checkpoints replay against the same sealed task suite, recording per-task success, partial completion, tool calls, retries, latency, token use, and safety violations. Forgetting is reported as backward transfer and per-window retention, not a single mean; policy drift uses balanced adversarial and benign probes so stricter refusal is not silently counted as better safety. Control runs with no update, prompt-only changes, retrieval-only changes, and shuffled or delayed update data isolate what actually changed. If the update improves new tasks but degrades old ones, the tradeoff is exposed directly. A diagnostic checklist pins versions, isolates network access, snapshots files and retrieval indexes, randomizes task order, seeds components, and repeats runs to estimate variance, with predefined stopping and rollback criteria. The evidentiary boundary: benchmark results describe behavior under the tested interface, not internal representations or stability under unseen update streams.

## Claims drawn from this source

- **Average post-update accuracy hides catastrophic forgetting, reward hacking, and refusal/escalation changes.** The discussion warns that reporting only average task accuracy after updates can mask catastrophic forgetting, reward hacking, and changes in refusal or escalation behavior.
- **The evaluation splits four objects.** A credible continual-learning evaluation splits frozen base tasks, newly introduced tasks, policy/security probes, and the exact update stream.
- **Each run records provenance fields.** Each run needs timestamps, model or checkpoint IDs, tool permissions, retrieval contents, prompt/system-prompt versions, and whether the agent can revisit prior trajectories.
- **Rolling checkpoints replay against a sealed task suite.** A reproducible harness uses rolling checkpoints and replay every checkpoint against the same sealed task suite, recording per-task success, partial completion, tool calls, retries, latency, token use, and safety violations.
- **Forgetting is reported as backward transfer and per-window retention.** The discussion recommends reporting backward transfer and per-window retention rather than a single mean for forgetting.
- **Policy drift uses balanced adversarial and benign probes.** Probes must stay balanced so stricter refusal is not silently counted as better safety.
- **Control runs isolate what changed.** Include control runs with no update, prompt-only changes, retrieval-only changes, and shuffled or delayed update data.
- **The tradeoff between new and old tasks must be exposed.** If the full update improves new tasks but degrades old ones, the report should expose that tradeoff directly.
- **Diagnostic checklist and rollback criteria.** Pin software and model versions, isolate external network access, snapshot available files and retrieval indexes, randomize task order, seed stochastic components, repeat enough runs to estimate variance, and predefine stopping and rollback criteria such as loss on a protected task set, unsafe tool use, or refusal-rate movement.
- **Benchmark results do not prove deployment stability.** Benchmark results describe behavior under the tested interface; they do not prove internal representations changed or that deployment policy will remain stable under unseen update streams.
