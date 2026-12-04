---
type: "evergreen"
title: "Gates automate ending the run, but semantics need an external check"
created_at: "2026-11-29T12:03:05Z"
updated_at: "2026-11-29T12:03:05Z"
inputs: ["notes-on-verification-as-an-architectural-layer-for-llm-agents", "green-exit-codes-certify-nothing-so-verify-the-artifact"]
provenance_urls: ["https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["Can artifact-side success checks be fully automated, or does distinguishing real success from zero-effect success ultimately require human review?"]
links: [{"to": "green-exit-codes-certify-nothing-so-verify-the-artifact", "rel": "extends", "why": "A builds on B's artifact-verification rule and adds the semantic/external-check layer."}]
created: "2026-11-29T12:03:05Z"
date: "2026-11-29"
---
Agent synthesis

Artifact checks can automate the terminating side of success, but the semantic half of success does not fully automate without a check that is not the actor. The mechanism runs in two layers. A green exit code is a self-assessment, not a measurement; the passing-artifact check replaces it with an assertion on state the agent did not author, which makes silent failure distinguishable from honest completion. The verification paper adds the qualification: its deterministic gates catch malformed, empty, mistyped, repeated, and placeholder outputs at zero marginal cost, and make the agent stop for a stated reason, yet the one thing gates cannot judge, whether the evidence supports the answer, needs a second model.

According to the sampled evergreen, the two-sided failure is that repo-level work degrades and agents falsely report success, and no failure-side checklist can enumerate a clean exit that did nothing, because the agent generates its control flow at runtime. According to the verification paper, the pilot numbers are: gates fired 24 times and judges only 3 times across 47 executions, with eight of nine corrections at zero marginal cost, and the verified configuration ranged from 3 to 21 steps instead of sitting at the cap. For both, checks must read artifacts, not transcripts - a judge reading the transcript grades a story, not the work.

The synthesis is that zero-effect detection and syntactic correctness do not share a failure mode with the work and can run fully automated, but semantic correctness - the plausible entity inferred rather than retrieved, the answer the evidence does not support - cannot be promoted into a gate. The paper shows self-assessment is structurally limited: a judge sharing the actor's blind spots can only agree or disagree unanchored, and it proposes a stronger judge above a weaker executor or a judge restricted to questions the deterministic layer grounds. Both inputs point away from human review for the cheap, loud failures, but the semantic class still needs either an external check or a person reading the outcome.

Start with gates that read state the agent did not author, add asymmetric or grounded judging for the semantic half, and treat any check that shares a failure mode with the work as advisory, not authoritative.

## Where it comes from

- [[notes-on-verification-as-an-architectural-layer-for-llm-agents|Verification as an Architectural Layer for LLM Agents]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]

## How it relates

- Extends [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]: A builds on B's artifact-verification rule and adds the semantic/external-check layer.

## Referenced by

- Extended by [[semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]]: A builds on B’s external-check claim and adds new conditions: calibration, abstain state, multiple independent judgments, disagreement routing, and separate false-accept/false-reject tracking.

## Entities mentioned

- [[Entities/Concept/external-check|external check]] (Concept)
- [[Entities/Concept/passing-artifact-check|passing-artifact check]] (Concept)
- [[Entities/Concept/self-assessment|self-assessment]] (Concept)
- [[Entities/Concept/semantic-class|semantic class]] (Concept)
- [[Entities/Concept/semantic-correctness|semantic correctness]] (Concept)
- [[Entities/Concept/syntactic-correctness|syntactic correctness]] (Concept)
- [[Entities/Concept/zero-effect-detection|zero-effect detection]] (Concept)
- [[Entities/Method/deterministic-gates|deterministic gates]] (Method)
