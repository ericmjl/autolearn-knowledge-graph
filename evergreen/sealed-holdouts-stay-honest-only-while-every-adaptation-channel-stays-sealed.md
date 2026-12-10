---
type: "evergreen"
title: "Sealed holdouts stay honest only while every adaptation channel stays sealed"
created_at: "2026-12-10T22:15:26Z"
updated_at: "2026-12-10T22:15:26Z"
inputs: ["notes-on-preventing-train-test-leakage-in-private-llm-evaluation-sets", "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest", "hold-the-held-out-set-untouched-until-the-final-evaluation-never-during-the-loop"]
provenance_urls: ["https://qabattle.com/blog/preventing-leakage-private-llm-evaluation-sets", "https://levystreet.com/engineering/ai-agent-evaluations/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://yoonholee.com/meta-harness/", "https://arxiv.org/html/2608.24804v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do teams verify a sealed agent-eval holdout stays uncontaminated when models are retrained on fresh data?"]
---

# Sealed holdouts stay honest only while every adaptation channel stays sealed

Agent synthesis

A sealed holdout means something only while every channel that adapts to its results stays outside the measurement. Prompt edits, fine-tuning records, retrieval indexes, grader calibration, debugging notes and release-result disclosure each close the holdout. A score from a holdout contaminated through any of them measures familiarity with the test as much as generalization to the product risk, so the holdout is a property of the lineage and the exposure log, not of the cases.

The discipline behind that claim is a lineage ledger plus a quarantine rule. Per [[notes-on-preventing-train-test-leakage-in-private-llm-evaluation-sets|the new source note]], every root source and derived example gets a stable root, family, example and transformation identifier, paraphrases point back to the original case, conversation turns share a group key, and exposure events (export, reviewer assignment, prompt-debug session, fine-tuning inclusion, retrieval indexing, incident reproduction, release-result disclosure) get append-only records, so a later auditor can reconstruct which independence claims remain plausible. The split happens by family, not by random row: the group goes first into development, validation or holdout, using the broadest relationship that could transfer an answer, with time boundaries combined with family checks. Cases exposed or unresolved get quarantined into development, investigation or removal, never argued clean by default.

That does not replace the cadence in [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|the sampled sealed-holdout note]]: a smoke suite on every change, a full suite with repeats at release, the holdout only before model or provider upgrades, and a weekly feed of real production failures into the suite. The roles also stay separate: the development set is expected to be inspected and optimized against, the shadow set supports periodic internal checks with restricted visibility, and the sealed set answers infrequent high-stakes release questions with the strongest controls. A case disclosed for debugging is marked exposed immediately and leaves future claims of unseen performance, and replenishment needs the same provenance scan and calibration as the original set. The lineage discipline adds the layer underneath the cadence: a per-slice integrity status (clean, partially exposed, unverified, invalid) reporting next to the uncertainty interval and the score, so no leader averages away integrity uncertainty.

The harness-evolution holdout in [[hold-the-held-out-set-untouched-until-the-final-evaluation-never-during-the-loop|the hold-the-held-out-set note]] carries the same shape to harness evolution: the proposer never reads the held-out set during the loop, and the final evaluation is where the holdout earns its verdict. A model retrained on fresh data after a failure review has spent the holdout even when no example was copied into training data, because the adaptation happened elsewhere in the lineage. Keep the holdout out of every adaptation channel, report integrity status per slice next to the score, and invalidate and rerun the affected comparison when exposure changes the claim.

## Where it comes from

- [[notes-on-preventing-train-test-leakage-in-private-llm-evaluation-sets|Preventing Train-Test Leakage in Private LLM Evaluation Sets]]

## What this builds on

- [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]
- [[hold-the-held-out-set-untouched-until-the-final-evaluation-never-during-the-loop|Hold the held-out set untouched until the final evaluation, never during the loop]]
