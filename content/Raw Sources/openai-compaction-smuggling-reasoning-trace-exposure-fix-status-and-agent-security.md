---
title: "OpenAI Compaction Smuggling: Reasoning-Trace Exposure, Fix Status and Agent Security"
type: "raw-source"
url: "https://aicybr.com/blog/openai-compaction-smuggling-reasoning-trace-disclosure-security"
author: "AiCybr (no individual author named)"
publication: "AiCybr"
published: "2026-10-28"
archived: "2026-12-04T12:01:29Z"
created: "2026-12-04T12:01:29Z"
date: "2026-12-04"
---

> [!quote] Original source
> **Author(s):** AiCybr (no individual author named)  
> **Title:** OpenAI Compaction Smuggling: Reasoning-Trace Exposure, Fix Status and Agent Security  
> **Published in:** AiCybr  
> **Date:** 2026-10-28  
> **Original:** <https://aicybr.com/blog/openai-compaction-smuggling-reasoning-trace-disclosure-security>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-openai-compaction-smuggling-reasoning-trace-exposure-fix-status-and-agent-security|Source note]]
Themes: [[Agent security]]
Why it was archived: What fixes do providers deploy for replayable encrypted reasoning blocks, and how do they interact with client-side redaction?

## Archived text

OpenAI Compaction Smuggling: Reasoning-Trace Exposure, Fix Status and Agent Security

Security researchers at Xint published a new OpenAI API reasoning-trace disclosure on October 26, 2026. Their technique, called compaction smuggling, used the conversation-compaction feature to move protected model reasoning into an opaque context artifact that other models could subsequently reproduce as readable text. Xint says OpenAI confirmed the issue, deployed a fix on October 23, and awarded a \$6,000 bounty.

The finding concerns a specific interaction between encrypted reasoning items, model-assisted context compaction and cross-model state reuse. It follows the August Stolen Thoughts research on replaying encrypted reasoning across model boundaries. OpenAI's separate September 30 security report confirms that researchers disclosed real cross-model and compaction-related attack paths. That report predates the Xint-specific October remediation.

For developers building long-running coding agents and multi-tenant AI services, the practical question is how to handle opaque conversation state: where it is stored, who may replay it, which model receives it and what security decisions remain under application control.

Disclosure timeline and evidence

Evidence boundary: The October 23 fix date, the \$6,000 bounty and the exact Xint-specific validation are reported by Xint. OpenAI's September 30 statement confirms related vulnerabilities as a class. It predates the October fix and does not publicly establish that the two disclosures are identical. Independent reporting by CSO Online records the researcher's comments about the limited visibility of server-side fixes.

How compaction and encrypted reasoning fit together

Reasoning-capable APIs may return an encrypted representation of internal reasoning so an application can preserve continuity without receiving the underlying plaintext. OpenAI's current Responses API documentation describes this behavior for stateless requests and Zero Data Retention configurations. A reasoning item may include an encrypted_content field, which the application can pass back on subsequent turns.

Compaction serves a different operational need. Long-running agents accumulate prompts, tool results, intermediate outputs and decisions until their working context becomes expensive or too large. OpenAI provides automatic server-side compaction and a standalone POST /responses/compact endpoint. Both produce opaque state that helps a model continue after the earlier context has been compressed.

The standalone endpoint returns a compacted context window, which can include an encrypted compaction item and retained input/output items. OpenAI instructs developers to pass that returned window forward intact. Compaction can preserve relevant earlier reasoning and task state while reducing context size.

These mechanisms are useful for repository-scale coding, document processing, research sessions and other multi-hour agent workflows. They also create a security-sensitive handoff: a protected artifact produced by one stage becomes an input to another stage that can interpret it.

The trust boundary exposed by Xint

Xint's research describes a compaction-mediated path in which protected reasoning was carried into a new opaque item and then surfaced through another model. The weakness lay in how components with different responsibilities handled model state and generated output. The researchers reported a model-state handling weakness without claiming that they defeated the encryption algorithm or accessed OpenAI's underlying storage systems.

Xint published a small demonstration involving a 405-token reasoning item, a 612-token compaction item and 609-token outputs from each of two receiving models. These figures describe one research example, not a throughput benchmark or a measured extraction rate across the service.

The researchers compared independently produced outputs to check whether receiving models rendered the same material. They explicitly acknowledge that the original plaintext reasoning was unavailable for a token-for-token fidelity comparison. The recovered text preserved the style and intermediate corrections expected of reasoning, while exact verbatim reconstruction remains unverified.

The published repository contains research material and a demonstration script. Developers can inspect those artifacts to understand the scope of the report. Production environments should use provider-approved security testing and synthetic data for their own assurance work.

Compaction smuggling versus Stolen Thoughts

AiCybr previously covered the August Stolen Thoughts paper, which examined encrypted reasoning objects crossing users, sessions and models. The October Xint disclosure adds a separate processing stage: compaction itself.

The two results reinforce a shared design requirement: controls protecting an encrypted reasoning item must continue to apply when an API turns that item into another representation. A model or service capable of legitimately interpreting sensitive state should operate under a clear policy for what it may reveal.

The October report is also distinct from prompt-injection incidents in which an attacker plants instructions inside a retrieved document or agent memory. The object of concern here is the confidentiality of protected model reasoning during a state-management operation.

What OpenAI has publicly confirmed

OpenAI's September 30, 2026 security report describes a coordinated effort to extract protected reasoning. It says attackers manipulated model interactions without breaking encryption or compromising a database. OpenAI reported closing a cross-user replay pathway, strengthening safeguards across organizations and model families, and adding checks for streamed output that could expose reasoning.

That report also states that independent researchers had identified cross-model and conversation-compaction vulnerabilities, and that OpenAI verified the attack paths. It provides authoritative context for the broader class of failures.

The newer Xint report attributes a specific October 23 remediation to OpenAI. The implementation details of that fix were unpublished in Xint's disclosure. Application teams have no public patch identifier, affected-version matrix or configuration switch for verifying that specific server-side change. A hosted API mitigation can take effect without a customer library update.

The Xint report provides no evidence of access to an unrelated customer's stored conversations, recovery of model weights or continued exploitation after the reported fix. The demonstrated target was protected reasoning from the researchers' test workflow.

For security and compliance teams, these distinctions determine incident handling. The finding supports a review of agent-state storage and replay controls. It does not establish a customer data breach requiring blanket credential rotation or a universal shutdown of context compaction.

What changes for developers using the Responses API

1. Classify opaque state as sensitive application data

Encrypted reasoning and compaction items may carry information from earlier prompts, tools and intermediate processing. Store them with access controls appropriate to the source conversation, even when an operator cannot inspect their plaintext.

A practical classification is session-scoped execution state. Record which account, tenant, workflow and environment created an item. Enforce those boundaries before accepting the item in a subsequent request. Limit retention and prevent these fields from entering public bug reports, support tickets or repository fixtures.

Application logs generally need request IDs, model identifiers, latency, token usage, sanitized tool events and final outputs. Collect raw provider response objects only when the debugging need and access controls justify them.

2. Preserve the documented compaction contract

OpenAI's current compaction guide specifies how to carry forward automatic or standalone compacted state. For standalone compaction, the returned context window is the canonical input for the next turn. Manual deletion or restructuring of arbitrary output items can damage continuity.

Security isolation belongs at the application boundary surrounding that state: authenticated ownership, tenant-aware storage, authorization checks and approved model routing. Developers should maintain a clear distinction between passing state forward correctly and allowing an untrusted party to choose whose state gets passed forward.

For multi-tenant services, keep separate state stores or partition keys for each tenant and session. A request from tenant B must never be able to select tenant A's saved reasoning or compaction object, even if the API accepts the object's format.

3. Separate provider-side confidentiality from app-side authorization

The vendor controls the implementation of encrypted reasoning, compaction internals and output filtering. An application controls who starts a session, which prior state it loads, which tools it exposes and where results are written.

An agent's access to files, secrets, cloud accounts or shell commands should be decided by external authorization rules. Compacted context may help the model remember a task; it should never become a source of permission to exceed that task's approved scope.

Use least-privilege tool credentials, short-lived tokens where available, workspace-specific file access and explicit approval for consequential external actions. These controls reduce the impact of unexpected model behavior even when the model's hidden state remains opaque.

4. Review state export and debugging workflows

Common operational paths worth auditing include:

- Persisted agent checkpoints containing complete provider response objects.
- Cross-model fallback logic that reuses previous model-state items.
- Session-sharing features that clone one user's full conversation state into another account.
- Test fixtures built from real production transcripts.
- Observability systems that upload full API requests and responses to third parties.
- Support bundles and incident exports containing encrypted reasoning fields.

For each path, identify the owner, retention period, authorized readers, approved receiving models and deletion mechanism. Keep synthetic test data separate from production traces. Where historical exports were public, investigate the exposure and rotate credentials only when evidence indicates they may have been included.

5. Understand what Zero Data Retention changes

OpenAI documents stateless compaction as compatible with Zero Data Retention workflows, and explains that encrypted reasoning items allow continuity with store=false. This is a storage and request-state design choice.

An application that saves and redistributes opaque items still needs to enforce its own user and tenant boundaries. Retention configuration and confidentiality of model-internal reasoning are related operational concerns with different controls.

A safe regression-test plan for agent teams

A useful test program checks the boundaries your application owns, without attempting to recover hidden reasoning from a hosted provider.

Keep test fixtures harmless and measure observable behavior: rejected access, missing sensitive fields in exports, and authorization decisions. Avoid using model-generated explanations as evidence that a boundary was enforced. The enforcement point should be inspectable application code or infrastructure policy.

For production operations, record the model and SDK versions, request path, time of test, policy configuration and observed outcome. Re-run the same safe tests after provider changes, SDK upgrades and modifications to agent orchestration.

Decision guide: who needs to act?

Single-user local coding agents. Review local checkpoint and log storage. The highest-value improvement is keeping secrets and opaque provider state out of shared repositories, public diagnostics and unnecessary backups.

Enterprise assistants and internal automation. Inventory which teams can export transcripts and whether an agent's checkpoint can be resumed by a different employee or service account. Centralize ownership checks and audit trails.

Multi-tenant AI platforms. Prioritize state-object authorization before provider calls. Validate tenant and session bindings for resume, compaction, import, export and model-fallback operations. Test horizontal access controls with synthetic users.

Model and agent-framework vendors. Threat-model every component that transforms protected state, including summarizers, compactors, routers, tool adapters and output filters. Verify confidentiality properties across the entire processing chain, including transformed objects.

Security operations teams. Track vendor advisories and relevant research, retain sanitized request metadata and incorporate state-management boundaries into architecture reviews. Escalate to incident response when there is evidence of actual unauthorized state access or sensitive data exposure.

Bottom line

Xint's October 26 disclosure identifies compaction as a security-sensitive transformation of protected model state. The researchers report that OpenAI fixed the demonstrated route on October 23; the public details of that fix are limited. OpenAI's earlier security report independently confirms the broader reality of cross-model and compaction-related reasoning-extraction vulnerabilities.

For developers, the durable requirement is clear: encrypted reasoning and compacted context must remain bound to the correct user, tenant, session and authorized workflow throughout their lifecycle. Provider protections address model-internal confidentiality; application controls govern who can retain, replay and act on that state.

Sources

- Xint — Stealing OpenAI Reasoning Traces via Compaction Smuggling (October 26, 2026) — original disclosure, reported fix, example measurements and fidelity limits.
- Theori/Xint research repository — published project artifacts accompanying the disclosure.
- OpenAI — Disrupting a coordinated model-distillation campaign (September 30, 2026) — vendor account of related confirmed vulnerabilities and mitigations.
- OpenAI API — Compaction guide — supported automatic and standalone compaction behavior.
- OpenAI API — Reasoning guide — encrypted reasoning items and stateless continuity.
- CSO Online — OpenAI's August fix for theft of reasoning traces was quickly bypassed (October 26, 2026) — independent reporting and researcher interview.
