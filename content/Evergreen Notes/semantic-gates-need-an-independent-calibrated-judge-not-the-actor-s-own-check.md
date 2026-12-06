---
type: "evergreen"
title: "Semantic gates need an independent, calibrated judge, not the actor's own check"
created_at: "2026-12-02T12:04:26Z"
updated_at: "2026-12-02T12:04:26Z"
inputs: ["notes-on-the-anatomy-of-an-ai-agent-architecting-reliable-quality-gates-for-non-deterministic", "gates-automate-ending-the-run-but-semantics-need-an-external-check"]
provenance_urls: ["https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What does the semantic-judge layer need to be structurally different from the executor to be trustworthy, and does it hold up when judge and executor share a base model?"]
links: [{"to": "gates-automate-ending-the-run-but-semantics-need-an-external-check", "rel": "extends", "why": "A builds on B’s external-check claim and adds new conditions: calibration, abstain state, multiple independent judgments, disagreement routing, and separate false-accept/false-reject tracking."}]
created: "2026-12-02T12:04:26Z"
date: "2026-12-02"
---
Agent synthesis

Semantic gates only hold up when the judge sits outside the actor: structured, calibrated, and structurally independent of the agent it grades. Deterministic gates can automate the terminating side of success, but the semantic half - whether the evidence supports the answer - needs a check that is not the actor producing the answer. The desplega gate article makes the mechanism concrete: the inner loop observes, plans, and acts while the outer loop validates contract, checks policy, verifies evidence, and authorizes side effect, with the semantic gate as the one layer that cannot be fully reduced to shape checks. It orders five layers from cheapest to most contextual: contract, policy, evidence, semantic, side-effect. The two-sided failure comes from the gates evergreen: repo-level work degrades and agents falsely report success, and the passing-artifact check replaces a self-assessment exit code with an assertion on state the agent did not author, while, according to the verification paper, the semantic half still needs a second model.

The synthesis is that the semantic judge must be structural, not philosophical. The gate article requires the judge to run only after deterministic checks, to emit structured output with an explicit abstain state, to run more than one independent judgment when risk warrants it, and to route disagreement to review rather than average it away. It warns that agreement does not prove truth: correlated judges share the same blind spot, and a reviewer model may inherit the generator's assumptions. Calibration against a versioned human-labeled set, with false accepts and false rejects tracked separately, is the counterweight. A judge sharing the actor's base model or prompt assumptions is not an external check at all; it is the actor agreeing with itself.

The sampled evergreen points the same direction: asymmetric or grounded judging for the semantic half, a reviewer restricted to questions the deterministic layer has already grounded, and human review only for the residual semantic failure class. The two inputs converge on a three-part shape: deterministic gates that read artifacts the agent did not author; an abstaining, calibrated, independently-run judge above them; and a human-or-second-model check at the boundary where the checked state and the work can share a failure mode. (see: gates automate the ending but semantics need an external check)

Run the deterministic gates first, then the judge, then review: start with checks that read state the agent did not author, add the semantic layer as a calibrated, abstaining, independent check that never bypasses hard policy, and treat any check sharing a failure mode with the work as advisory rather than authoritative.

## Where it comes from

- [[notes-on-the-anatomy-of-an-ai-agent-architecting-reliable-quality-gates-for-non-deterministic|The Anatomy of an AI Agent: Architecting Reliable Quality Gates for Non-Deterministic Workflows]]

## What this builds on

- [[gates-automate-ending-the-run-but-semantics-need-an-external-check|Gates automate ending the run, but semantics need an external check]]

## How it relates

- Extends [[gates-automate-ending-the-run-but-semantics-need-an-external-check|Gates automate ending the run, but semantics need an external check]]: A builds on B’s external-check claim and adds new conditions: calibration, abstain state, multiple independent judgments, disagreement routing, and separate false-accept/false-reject tracking.

## Referenced by

- Extended by [[an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]]: A builds on B's independent-judge claim by adding ordered authority, deterministic-check precedence, canary/holdout metering, and the point that calibration alone is not the fix.

## Entities mentioned

- [[Entities/Concept/abstain-state|Abstain state]] (Concept)
- [[Entities/Concept/calibration|calibration]] (Concept)
- [[Entities/Concept/judge|judge]] (Concept)
- [[Entities/Concept/second-model|Second model]] (Concept)
- [[Entities/Concept/semantic-gates|Semantic gates]] (Concept)
- [[Entities/Concept/semantic-half|Semantic half]] (Concept)
- [[Entities/Concept/three-part-shape|Three-part shape]] (Concept)
- [[Entities/Method/deterministic-gates|deterministic gates]] (Method)
- [[Entities/Dataset/versioned-human-labeled-set|Versioned human-labeled set]] (Dataset)
- [[Entities/Metric/false-accepts|False accepts]] (Metric)
- [[Entities/Metric/false-rejects|False rejects]] (Metric)
