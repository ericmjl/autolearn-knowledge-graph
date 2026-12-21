---
type: "evergreen"
title: "Production self-improving harnesses ship as reviewed PRs"
created_at: "2026-12-21T22:13:34Z"
updated_at: "2026-12-21T22:13:34Z"
inputs: ["notes-on-self-improving-harnesses-need-a-verifier-production-doesn-t-have-one", "clustered-failure-mechanisms-not-one-shot-wins-drive-harness-self-edits"]
provenance_urls: ["https://selfship.ai/blog/self-improving-harness-production/", "https://arxiv.org/html/2606.09498v1", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How does the harness cluster failed traces across a sequential task distribution, and how does the non-regression gate choose between regret orderings when evidence arrives recurrently?"]
---

# Production self-improving harnesses ship as reviewed PRs

Agent synthesis

Production self-improving harnesses ship as reviewed pull requests, not as benchmark mutations. In [[notes-on-self-improving-harnesses-need-a-verifier-production-doesn-t-have-one|the Selfship production source]], the benchmark loop loses its verifier when the harness serves real users, so the same three organs (generating trajectories, evaluating them, updating the harness) get rebuilt around evidence: raw traces coalesce into user-level stories, a model adjudicates each story with quoted evidence, and SQL computes the aggregates.

The shape matches [[clustered-failure-mechanisms-not-one-shot-wins-drive-harness-self-edits|the harness self-edits note]], which pairs clustered failure mechanisms with a non-regression gate. There, the proposer targets a cluster rather than a single win and the gate decides keep-or-reject; in production, stories cluster by intent, outcome, failure mode, and dominant friction, the fixing agent works in an ephemeral sandbox with no git write access and no network access, and branch creation, commit, push, and PR creation belong to deterministic orchestration code. Guardrails (file allow-lists, secret scans, a second review agent) run before a human sees the diff.

The synthesis is that the two gates move together, down one level. A cluster decides which failure pattern a fix should address, in the lab as tokens and traces and in production as stories, and the keep-or-reject decision lands on a human merge, with the verification metric outside the loop that proposes fixes. A post-deploy re-measurement of resolution rate decides whether the fix worked; a fix that merges without moving the number is a failed experiment, not a win. The fixed discipline is the same in both worlds: evidence before the edit, a gate before the merge, and a re-measurement after it.

Instrument the loop on user stories, keep the analysis agent read-only to the shipping machinery, and re-measure every merge against post-deploy conversations.

## Where it comes from

- [[notes-on-self-improving-harnesses-need-a-verifier-production-doesn-t-have-one|Self-Improving Harnesses Need a Verifier. Production Doesn't Have One.]]

## What this builds on

- [[clustered-failure-mechanisms-not-one-shot-wins-drive-harness-self-edits|Clustered failure mechanisms, not one-shot wins, drive harness self-edits]]
