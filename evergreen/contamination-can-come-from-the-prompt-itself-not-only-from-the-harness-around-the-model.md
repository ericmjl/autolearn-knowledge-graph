---
type: "evergreen"
title: "Contamination can come from the prompt itself, not only from the harness around the model"
created_at: "2026-12-02T10:02:05Z"
updated_at: "2026-12-02T10:02:05Z"
inputs: ["notes-on-tencent-workbuddy-bench-a-multi-domain-coding-agent-benchmark-with-contamination", "future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks"]
provenance_urls: ["https://arxiv.org/abs/2607.20911", "https://arxiv.org/html/2606.12344v2", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What other leakage channels survive a sealed harness beyond git history, and do they inflate coding-agent benchmark scores the same way?"]
links: [{"to": "future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks", "rel": "extends", "why": "A keeps the harness-side leakage point and adds a new task-side/prompt-side contamination channel."}, {"to": "a-leaky-harness-not-a-weak-proxy-is-what-breaks-held-out-checks", "rel": "extends", "why": "Note B builds on Note A's harness-leakage claim and adds the prompt/task-text contamination channel as a second required side."}]
---

# Contamination can come from the prompt itself, not only from the harness around the model

Agent synthesis

Contamination can come from the prompt itself, not only from the harness around the model. A sealed container removes the channels an auditor or agent can reach, but anything recoverable in an issue thread, pull request description, or commit message survives every seal, because the leak is in the task text rather than the environment. [[notes-on-tencent-workbuddy-bench-a-multi-domain-coding-agent-benchmark-with-contamination|The new source]] builds its four subsets (repository engineering, front-end, office workflows, security) by reverse-engineering real commits and pull requests and rewriting each as a short, colloquial, role-played request, so that no web search over the underlying thread returns the task. Contamination resistance has to live on both sides: the harness strips git history, network, and egress, and the task set is rewritten so it cannot be replayed or memorized from its source. The Claw-SWE-Bench finding (cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7) quantified the harness-side leak; Tencent WorkBuddy Bench targets the task-side leak the same way, with dataset versioning standing in for secrecy since the full task directories, tests, and reference solutions are openly released and auditable. The two channels are mirror images: both turn benchmark scores into answer retrieval wearing a measurement costume. Seal the harness and rewrite the prompt the same way, and treat any benchmark built from public issue text as an upper bound on ability, not a measurement of it.

## Where it comes from

- [[notes-on-tencent-workbuddy-bench-a-multi-domain-coding-agent-benchmark-with-contamination|Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction]]

## What this builds on

- [[future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]]

## How it relates

- Extends [[future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]]: A keeps the harness-side leakage point and adds a new task-side/prompt-side contamination channel.
- Extends [[a-leaky-harness-not-a-weak-proxy-is-what-breaks-held-out-checks|A leaky harness, not a weak proxy, is what breaks held-out checks]]: Note B builds on Note A's harness-leakage claim and adds the prompt/task-text contamination channel as a second required side.
