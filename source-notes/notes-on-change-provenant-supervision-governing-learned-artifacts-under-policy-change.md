---
type: "source-note"
title: "Notes on: Change-Provenant Supervision: Governing Learned Artifacts Under Policy Change"
raw: "change-provenant-supervision-governing-learned-artifacts-under-policy-change"
url: "https://arxiv.org/html/2609.28574"
created_at: "2026-12-18T07:03:00Z"
updated_at: "2026-12-18T07:03:00Z"
---

# Notes on: Change-Provenant Supervision: Governing Learned Artifacts Under Policy Change

- Source: [[change-provenant-supervision-governing-learned-artifacts-under-policy-change]]
- Link: <https://arxiv.org/html/2609.28574>

## What it says

The paper studies how a learned artifact stays admissible when the authority behind its supervision changes. A recorded dependency graph cannot certify its own completeness, so graph-scoped invalidation cannot be the final safety boundary. The authors separate recorded lineage, which proposes pre-revalidation impact scope and dependency explanations, from independent current-contract revalidation of every retained target, which supplies soundness relative to the declared contract. In a controlled harness with six role-separated amendments, transitive lineage recovered all 40 semantically invalidated amendment-target pairs while nominating 56 impact candidates, compared with 120 for document-wide invalidation, with 0.714 semantic precision. Real Qwen3-14B LoRA packages binding more than 1 GB of receipted bytes showed that stale and full-fresh adapters, trained on mutually exclusive supervision, emitted identical plans on all 80 authority-neutral test cases, and that byte-derived reconstruction plus sealed admission decisions refused the stale and naive-append packages while admitting full-fresh and lineage-selective ones.

## Claims drawn from this source

- **A recorded dependency graph cannot certify its own completeness.** The same recorded bytes for the lineage graph are compatible with two worlds, one complete and one with a hidden load-bearing edge, so no traversal over the graph alone can distinguish them; graph-scoped invalidation cannot be the final admission boundary.
- **Behavior does not certify derivation.** Stale and full-fresh Qwen3-14B LoRAs, trained on mutually exclusive targets for 32 affected cases, emitted identical plans on all 80 tested authority-neutral inputs; sampled output identity did not certify equal training provenance.
- **Transitive lineage narrows impact scope without losing semantic recall.** Complete transitive lineage recovered all 40 semantically invalidated amendment-target pairs while nominating 56 impact candidates, compared with 120 for document-wide invalidation; every lineage candidate had a declared dependency path to an amended clause, and 16 of the 56 remained content-valid under the amended verifier (0.714 semantic precision).
- **One missing load-bearing edge quietly breaks lineage.** Removing one graph-selected edge per amendment reduced aggregate semantic recall from 40/40 to 34/40; every resulting package remained byte-consistent and custody-valid, and independent current-contract revalidation found the one retained affected target in each package and refused all six promotions.
- **Custody and semantic currentness are separate properties.** The reconstructor admitted all six benign near-miss packages and refused all 16 damaged packages, yet incomplete-lineage packages passed custody; the final refusal came from current-contract revalidation, not from byte integrity.
- **Stale and naive-append supervision are refused, full-fresh and lineage-selective admitted.** Across the four artifact arms and six amendments, stale and naive-append packages were refused 6/6 and full-fresh and lineage-selective packages were admitted 6/6; in the real-adapter bridge, target sets were derived from training rows rather than arm labels and 1,027,917,767 receipted bytes were bound.
- **Hermetic builds do not settle normative admissibility.** A training build can be fully hermetic and reproducible while a target admitted under v1 becomes inadmissible under v2 because institutional authority changed; provenance hashing proves the recorded package has not changed, not that the supervision is still authorized.
