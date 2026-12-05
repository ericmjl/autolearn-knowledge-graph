---
type: "source-note"
title: "Notes on: The Anatomy of an AI Agent: Architecting Reliable Quality Gates for Non-Deterministic Workflows"
raw: "the-anatomy-of-an-ai-agent-architecting-reliable-quality-gates-for-non-deterministic"
url: "https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates"
created_at: "2026-12-02T12:03:10Z"
updated_at: "2026-12-02T12:03:10Z"
created: "2026-12-02T12:03:10Z"
date: "2026-12-02"
---
- Archived full text: [[the-anatomy-of-an-ai-agent-architecting-reliable-quality-gates-for-non-deterministic|Full archived text, with credits]]
- Link: <https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates>

## What it says

According to the source, an agent is a probabilistic feedback system wrapped in a deterministic acceptance boundary. The inner loop is observe, plan, act, observe; the outer loop is validate contract, check policy, verify evidence, authorize side effect. Acceptance, not generation, must be made deterministic: the agent proposes, deterministic code authorizes. A single assertion cannot cover agent correctness, so a conjunction of independent gate layers ordered from cheapest to most contextual does the job: contract, policy, evidence, semantic, and side-effect. Semantic judges carry what exact assertions cannot, but they are non-deterministic themselves, so they must run after deterministic checks, use structured output, run more than one independent judgment when risk warrants it, and route disagreement to review rather than majority-vote it away.

## Claims drawn from this source

- **An agent is a five-part feedback system, not an LLM with function calling.** Five separable parts: an objective, an observation builder, a policy that proposes the next action, tools that change or inspect the environment, and a termination policy. Reliability problems appear at the joins: stale observations, malformed tool arguments, partial writes, duplicated retries, and a model that declares victory without evidence.
- **The outer control loop owns production truth.** The inner agent loop is probabilistic: observe, plan, act, observe. The outer control loop is deterministic: validate contract, check policy, verify evidence, authorize side effect. The inner loop may explore; the outer loop owns production truth.
- **No single assertion covers agent correctness; gates stack in layers.** JSON Schema can prove shape, not truth; an LLM judge can assess meaning but is itself non-deterministic; a browser assertion can confirm visible state while missing an unauthorized API call. The article builds a conjunction of five layers ordered cheapest to most contextual: contract, policy, evidence, semantic, side-effect.
- **Treat the agent as an untrusted proposal engine.** A typed, observable, fail-closed quality boundary goes between the reasoning loop and the systems it can change. The practical problem is not making generation deterministic but making acceptance deterministic.
- **Evidence gates require fresh receipts from the system of record, not the agent's narration.** The agent should never return a bare done. Require claims tied to machine-checkable evidence, and treat narration as untrusted: query the system of record with the run's tenant and operation ID.
- **Semantic judges run only after deterministic checks, with structured output and independent judgment.** Some requirements cannot be reduced to exact assertions; the support reply naming the concern is semantic. Use a judge only after deterministic checks, request structured output, run more than one independent judgment when the risk warrants it, and route disagreement to review.
- **Agreement between judges does not prove truth; correlated judges share blind spots.** Agreement does not prove truth; correlated judges can share the same blind spot. Calibrate the rubric against a versioned human-labeled set, track false accepts and false rejects separately, and test the gate against known-good production examples before making it blocking. A reviewer model may inherit the generator's assumptions.
- **Irreversible side effects need idempotency plus server-side atomic enforcement.** Validation can become stale between checking and writing; place authorization at the commit boundary and make retries idempotent. The endpoint expects the service to enforce a unique idempotency key atomically with the write, returning the original receipt on replay.

## Entities mentioned

- [[Entities/Concept/deterministic-checks|deterministic checks]] (Concept)
- [[Entities/Concept/evidence-gates|Evidence gates]] (Concept)
- [[Entities/Concept/idempotency|Idempotency]] (Concept)
- [[Entities/Concept/inner-loop|Inner loop]] (Concept)
- [[Entities/Concept/irreversible-side-effects|Irreversible side effects]] (Concept)
- [[Entities/Concept/outer-control-loop|Outer control loop]] (Concept)
- [[Entities/Concept/rubrics|rubrics]] (Concept)
- [[Entities/Concept/system-of-record|System of record]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/semantic-judges|Semantic judges]] (Method)
- [[Entities/Tool/json-schema|JSON Schema]] (Tool)
- [[Entities/Dataset/versioned-human-labeled-set|Versioned human-labeled set]] (Dataset)
