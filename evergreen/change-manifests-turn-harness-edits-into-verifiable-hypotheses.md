---
type: "evergreen"
title: "Change manifests turn harness edits into verifiable hypotheses"
created_at: "2026-12-11T02:13:40Z"
updated_at: "2026-12-11T02:13:40Z"
inputs: ["notes-on-ahe-deep-dive-how-coding-agent-harnesses-automatically-evolve", "harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle"]
provenance_urls: ["https://dev.to/luhuidev/ahe-deep-dive-how-coding-agent-harnesses-automatically-evolve-2him", "https://wenwen-d.github.io/blog/harness-delta-attribution/", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["Can harness-evolution shortcuts be detected automatically so the held-out oracle doesn't rely on manual review?"]
---

# Change manifests turn harness edits into verifiable hypotheses

Agent synthesis

Harness edits become falsifiable hypotheses when every modification lands in a manifest that names what it fixes and what it might harm. The mechanics come from [[notes-on-ahe-deep-dive-how-coding-agent-harnesses-automatically-evolve|the AHE source]]: a harness breaks into prompts, tool descriptions, tool implementations, middleware, skills, sub-agents, and memory, each a file with its own registration, and after each edit the evolve agent writes a change manifest that records the failure pattern being addressed, why that component was chosen, which tasks are expected to be fixed, which might regress, and the constraint strength. The next evaluation round checks the prediction and rolls back when the manifest lies.

The manifest gives the held-out gate a ledger. In [[harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer|the HDA note]], overfitting dominates ALFWorld (98% of the aggregate gain) and a meta-option carries 79% of LiveMath's, while in [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|the oracle note]] the held-out set is the promotion gate. The manifest closes the loop the oracle cannot close alone: which edits claimed what, which predictions survived the next round, and which edits silently died. In [[notes-on-ahe-deep-dive-how-coding-agent-harnesses-automatically-evolve|the AHE source]], the closed loop is evaluate, diagnose, modify, verify, rollback, with every edit in files and the whole process leaving an auditable evidence chain.

The caveat is real and worth naming. In [[notes-on-ahe-deep-dive-how-coding-agent-harnesses-automatically-evolve|the AHE source]], the framework predicts which changes fix problems well, far better than random, but judging which changes harm other tasks stays weak; the proxies it offers are not a substitute for the held-out set. A shortcut decomposition tells the team what to measure, and a manifest-backed loop tells the team whether the measurement survived. A modification that holds up under a verified manifest survives; one that does not becomes a rollback event, not a silent cost.

Require a manifest beside the held-out delta before trusting an evolved harness. Treat the manifest as the standing record of what each edit claims, and gate promotion on the oracle confirming that the claims held up.

## Where it comes from

- [[notes-on-ahe-deep-dive-how-coding-agent-harnesses-automatically-evolve|AHE Deep Dive: How Coding Agent Harnesses Automatically Evolve]]

## What this builds on

- [[harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer|Harness-evolution gains decompose into shortcuts, compute, and small residual transfer]]
- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]
