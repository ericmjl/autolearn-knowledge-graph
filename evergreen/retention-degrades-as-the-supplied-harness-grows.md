---
type: "evergreen"
title: "Retention degrades as the supplied harness grows"
created_at: "2026-12-22T16:09:25Z"
updated_at: "2026-12-22T16:09:25Z"
inputs: ["notes-on-evoharnessbench-can-your-agents-keep-pace-with-an-evolving-harness", "guarded-harness-evolution-trades-adaptation-for-retention"]
provenance_urls: ["https://arxiv.org/html/2609.04280", "https://arxiv.org/html/2608.19013", "https://arxiv.org/html/2609.02889", "https://arxiv.org/html/2608.08466", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["When a budgeted harness update wins on retention, does the historical-loss budget hold when the backbone model is frozen but the task stream shifts distribution, or does retention degrade silently?"]
---

# Retention degrades as the supplied harness grows

Agent synthesis

Retention degrades as the externally supplied harness grows, not only as the tasks drift. In [[notes-on-evoharnessbench-can-your-agents-keep-pace-with-an-evolving-harness|the EvoHarnessBench source]], frontier agents lose competence on previously solved tasks simply because the harness expands, with deployment backward transfer negative on both EOG and ALE even though the required capabilities remain available and the model weights stay frozen. A budget that guards task-stream drift, like the single historical-loss budget in [[guarded-harness-evolution-trades-adaptation-for-retention|the guarded-harness note]], does not see this failure mode directly: the harness itself is the non-stationarity, and the budget cannot see it from the task stream.

The tension sharpens the picture. [[notes-on-evoharnessbench-can-your-agents-keep-pace-with-an-evolving-harness|The EvoHarnessBench source]] reports that GEPA and Meta-Harness push backward transfer positive on the tools axis while forward transfer on newly introduced tasks falls to -28.5% and -11.1% on ALE. The agent-pool axis is the sharpest case: deployment Codex reaches -34.7% backward transfer, and forgotten tasks show delegation drift rising from 13% to 25% as the pool grows. Harness-induced forgetting is not a single failure mode; tools enlarge the executable action space, skills must be retrieved and engaged, and agents add delegation and coordination demands.

This is the complement to [[guarded-harness-evolution-trades-adaptation-for-retention|the guarded-harness note]]'s budget: the historical-loss budget guards task drift, but the retention check must be computed on the harness trajectory itself, stage by stage, not from a single scalar. EvoHarnessBench reports relative Forward Transfer and relative Backward Transfer separately for every stage, because a system can improve overall while becoming less effective at either exploiting new capabilities or preserving prior competence. Measure current improvement and historical retention per axis through every stage, and gate an update on both together, rather than on aggregate gain alone (see: [[guarded-harness-evolution-trades-adaptation-for-retention|guarded updates trade adaptation for retention]]).

## Where it comes from

- [[notes-on-evoharnessbench-can-your-agents-keep-pace-with-an-evolving-harness|EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness?]]

## What this builds on

- [[guarded-harness-evolution-trades-adaptation-for-retention|Guarded harness evolution trades adaptation for retention]]
