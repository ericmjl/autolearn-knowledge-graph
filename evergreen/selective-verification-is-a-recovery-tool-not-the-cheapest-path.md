---
type: "evergreen"
title: "Selective verification is a recovery tool, not the cheapest path"
created_at: "2026-12-19T21:10:36Z"
updated_at: "2026-12-19T21:10:36Z"
inputs: ["notes-on-think-again-or-think-longer-selective-verification-for-budget-aware-reasoning", "independent-verification-beats-shared-visibility-for-agent-quality", "a-same-model-verifier-must-test-disagreement-and-consensus"]
provenance_urls: ["https://arxiv.org/html/2606.19808", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://www.alphaxiv.org/abs/2610.00972", "https://ai.info/literacy/ai-agents/verifiers-tests-critics-outcomes", "https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework/"]
refutation_status: "untested"
answers_questions: ["If correct answers already sit in the pool, when does selection-only verification beat the generator, and how does that interact with consensus testing?"]
---

# Selective verification is a recovery tool, not the cheapest path

Agent synthesis

Selective verification fixes the post-generation call where it pays, but it is not the cheapest path. A longer initial solve reaches the same accuracy with far fewer realized tokens.

The controller is a serving-layer decision over serving-visible attempt state. On MATH500 it verifies only attempts worth re-checking: 76.3% accuracy against 75.5% for always verifying, 26.8% fewer post-generation tokens, and harmful flips cut from 2.2% to 1.0%. In frozen transfer to GSM8K it checks only 3.0% of examples, lifting accuracy from 93.4% to 94.5% and cutting verification tokens by 91.2%, yet an 8,192-token initial solve matches that accuracy with 28% fewer total tokens.

In [[independent-verification-beats-shared-visibility-for-agent-quality|the selection-vs-generation note]], correct answers already sit in the pool and selection, not generation, is the binding constraint. In [[notes-on-think-again-or-think-longer-selective-verification-for-budget-aware-reasoning|the SeVRA source]], tune the initial budget first; selective recovery pays when explicit checks, bounded retries, or answer-change auditing matter. Selection and budget allocation solve different problems.

Consensus testing pushes in the same direction. In [[a-same-model-verifier-must-test-disagreement-and-consensus|the consensus note]], 34% of ten-rollout consensus claims were judged incorrect and correct candidates appeared in 74% of disputed claims. A verifier that trusts the first answer, or only the majority, inherits the majority's error. Selective verification attacks a different point: whether the current attempt deserves a second call. Both reject the default that a first answer is final.

Always-on verification is the failure mode. On CommonsenseQA, it lowers accuracy by 4.17 points with a 5.94% harmful-flip rate, while Self-Consistency@5 improves accuracy by 1.88 points at about five times the realized token cost. Tune the initial budget first, then add selective recovery when auditability, bounded retries, or regression-risk control matter (see: [[independent-verification-beats-shared-visibility-for-agent-quality|selection is the binding constraint when correct answers already sit in the pool]]).

## Where it comes from

- [[notes-on-think-again-or-think-longer-selective-verification-for-budget-aware-reasoning|Think Again or Think Longer? Selective Verification for Budget-Aware Reasoning]]

## What this builds on

- [[independent-verification-beats-shared-visibility-for-agent-quality|Independent verification beats shared visibility for agent quality]]
- [[a-same-model-verifier-must-test-disagreement-and-consensus|A same-model verifier must test disagreement and consensus]]
