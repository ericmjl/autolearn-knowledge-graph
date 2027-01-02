---
type: "evergreen"
title: "A surviving gain is bounded by the evaluated counterfactual family"
created_at: "2027-01-02T12:04:48Z"
updated_at: "2027-01-02T12:04:48Z"
inputs: ["notes-on-held-out-tasks-as-a-harness-shortcut-defense-agentpatterns-ai", "credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives"]
provenance_urls: ["https://agentpatterns.ai/patterns/anti-patterns/held-out-tasks-as-shortcut-defense/", "https://redreamality.com/blog/bad-genius-counterfactual-harness-evolution/", "https://arxiv.org/html/2507.05619v2", "https://arxiv.org/abs/2609.18366", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["Does a valid-protocol transform survive when both search and held-out tasks share a benchmark-wide shortcut, and what evidence bounds the surviving gain?"]
---

# A surviving gain is bounded by the evaluated counterfactual family

Agent synthesis

Held-out tasks resample the semantic question and leave the benchmark protocol fixed, so a shortcut that lives in the protocol survives the swap. In [[notes-on-held-out-tasks-as-a-harness-shortcut-defense-agentpatterns-ai|the held-out-tasks source]], the counterfactual protocol change moves the one variable held-out tasks cannot: on CHASE's first round the Challenger re-encoded retrieved text as table context and moved the evolved harness's gain over its starting harness from 8.16% on the released benchmark to -5.10% on the counterfactual, with question, answer and documents untouched. On the 208 Syn-Ledger certification tasks, the same method gained 23.08% under the shortcut-neutralized benchmark against 5.29% released, with absolute scores falling from 87.18% to 38.30%. A flat held-out score certifies nothing about shortcut-freeness; it only certifies that the tasks changed.

A surviving gain is bounded by the evaluated family, not the benchmark. The seven validity invariants gate each transformation and the archived transforms bind later rounds, so what the archive measures is the shortcut-free gain over the family the search actually explored, not the shortcut-free gain of the harness. The scoped scope statement: results cover the evaluated counterfactual family, whose coverage is limited by the three-round search budget, so a clean archive reads stronger than it is. This extends [[credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|the credit-a-harness-gain evergreen]]'s credit rule with the second half of the evidence: the transform says what survives inside the evaluated family, and only the family, not the whole benchmark.

The cost is real. The counterfactual search ran 2.47 times the attempts and 2.43 times the tokens of the fixed-gate baseline, and one archived counterfactual can consume a whole round: every second-round candidate violated the epsilon=0.05 constraint despite released gains as high as 15.31%, so the method fell back to the original harness. Run released gain next to surviving gain and name the family coverage, price the counterfactual search against the fixed-gate baseline, and treat surviving gain as bounded evidence, not a certificate.

## Where it comes from

- [[notes-on-held-out-tasks-as-a-harness-shortcut-defense-agentpatterns-ai|Held-Out Tasks as a Harness Shortcut Defense — AgentPatterns.ai]]

## What this builds on

- [[credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]]
