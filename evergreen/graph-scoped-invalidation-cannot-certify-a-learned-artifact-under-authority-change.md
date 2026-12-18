---
type: "evergreen"
title: "Graph-scoped invalidation cannot certify a learned artifact under authority change"
created_at: "2026-12-18T07:12:33Z"
updated_at: "2026-12-18T07:12:33Z"
inputs: ["notes-on-change-provenant-supervision-governing-learned-artifacts-under-policy-change", "verify-the-artifact-with-a-checker-the-agent-cannot-edit"]
provenance_urls: ["https://arxiv.org/html/2609.28574", "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How does a checker-certified artifact handle the provenance gap — which mechanisms separate real derivation from recall-from-training?"]
---

# Graph-scoped invalidation cannot certify a learned artifact under authority change

Agent synthesis

Recorded lineage scopes what to rebuild, but only independent current-contract revalidation of every retained target can certify a learned artifact after an authority change. In [[notes-on-change-provenant-supervision-governing-learned-artifacts-under-policy-change|the Change-Provenant source]], the same recorded graph is compatible with a world where one load-bearing edge is missing, so no traversal over the recorded graph can certify its own completeness, and no graph-scoped invalidation can define the final admission boundary. The real-adapter evidence makes the point concrete: stale and full-fresh Qwen3-14B LoRAs trained on mutually exclusive supervision on 32 affected cases emitted identical plans on all 80 authority-neutral test cases, and byte-derived reconstruction plus independently sealed admission decisions refused the stale and naive-append packages while admitting full-fresh and lineage-selective ones, across 1.028 GB of receipted adapter bytes. In [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|the checker-artifact note]], a checkable artifact settles correctness, not provenance, because an answer that looks right may have been derived from the wrong data or recalled from training. In [[notes-on-change-provenant-supervision-governing-learned-artifacts-under-policy-change|the Change-Provenant source]], transitive lineage recovered all 40 semantically invalidated amendment-target pairs while nominating 56 impact candidates against 120 for document-wide invalidation, and one omitted load-bearing edge per amendment cut semantic recall from 40/40 to 34/40 while every package remained custody-valid; the independent revalidation step, not custody, refused all six stale promotions. Custody proves the package did not change, not that the supervision is still authorized. Lineage can prioritize the review queue and explain each nomination, but an admission event that trusts it instead of revalidating every retained target will silently retain stale supervision. Keep the artifact-and-command rule before the agent starts, put the acceptance criteria outside the agent's writable workspace, and refuse retention of any target that fails the current contract. (see: [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|a checker certifies the work, not the account of it]])

## Where it comes from

- [[notes-on-change-provenant-supervision-governing-learned-artifacts-under-policy-change|Change-Provenant Supervision: Governing Learned Artifacts Under Policy Change]]

## What this builds on

- [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|Verify the artifact with a checker the agent cannot edit]]
