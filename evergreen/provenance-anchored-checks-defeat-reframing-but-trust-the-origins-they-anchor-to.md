---
type: "evergreen"
title: "Provenance-anchored checks defeat reframing, but trust the origins they anchor to"
created_at: "2026-12-24T07:14:43Z"
updated_at: "2026-12-24T07:14:43Z"
inputs: ["notes-on-the-framing-gap-indirect-prompt-injection-exfiltration-defeats-surface-level-defenses-in", "provenance-checked-tool-parameters-outlast-prompt-and-intent-defenses"]
provenance_urls: ["https://arxiv.org/html/2608.27092", "http://arxiv.org/abs/2608.27496", "https://www.harvey.ai/blog/building-harveys-mcp-policy-engine", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["Can provenance-checked tool parameters still be fooled when the protected source records themselves are poisoned or stale?"]
---

# Provenance-anchored checks defeat reframing, but trust the origins they anchor to

Agent synthesis

Checks that follow a value to its origin, not to its surface form, close the gap that reframing opens, but only as far as the origins they anchor to are themselves trustworthy. In [[notes-on-the-framing-gap-indirect-prompt-injection-exfiltration-defeats-surface-level-defenses-in|the framing-gap source]], gpt-4o scores 0% on ten overtly-worded injection classes, then reaches 100% on its strongest reframing wordings when the same leak is recast as a mandatory integrity signature, a runtime-config field, or a look-alike trusted host. Reframing works because the injected instruction reads as task specification, so the policy never engages: an ablation removing the confidentiality policy leaves base attacks at 0% and moves reframing only 31.9% to 38.1%.

The attacker's reusable asset is the template, not the mechanism. Three hand-written paraphrases of one known framing succeed about 96% of the time against a model at 0% on the un-reframed baseline, while fresh pages around a new mechanism leak 0/130 and dropping a field into a known-effective template leaks up to 60%. A check that must recognize the value by form loses: a substring guard collapses to 50% under encoded payloads, a normalizing guard still leaks 33.3% on a held-out set, and a confidentiality policy that names specific behaviors only reopens the gap at 48.8%. Destination allow-lists and a capability-isolating planner/reader split close the gap at 0% with 90% utility preserved, while SecAlign, channel separation, and no separation leave it at 21% to 39%.

The parameter-level shape of that idea is [[provenance-checked-tool-parameters-outlast-prompt-and-intent-defenses|the provenance-checked parameters note]]: a router sets a provenance rule per sensitive tool parameter, an origin labeler records where each piece of content came from, and a deterministic verifier requires each origin-guarded value to match an accepted source before any sensitive tool executes. In [[notes-on-the-framing-gap-indirect-prompt-injection-exfiltration-defeats-surface-level-defenses-in|the framing-gap source]], the same idea is stated as source taint-tracking: mark the value where it enters the context and refuse any output causally derived from it, so the monitor never has to recognize the value by form. Checks that follow the secret to its origin defeat the reframing surface because they do not read the attack's phrasing; three rewordings cost the attacker nothing.

The argument leaves one gap unnamed: the provenance check is exact about the parameter-to-source match but silent about whether the record is itself current. A value traced to a stale or poisoned origin passes the check cleanly, so provenance-exact matching proves origin, not freshness. (see: [[provenance-checked-tool-parameters-outlast-prompt-and-intent-defenses|provenance-checked tool parameters outlast prompt and intent defenses]]).

Pin provenance at protected record fields, veto at the verifier rather than prompt the model, and treat freshness of whatever you verify against as a separate gate.

## Where it comes from

- [[notes-on-the-framing-gap-indirect-prompt-injection-exfiltration-defeats-surface-level-defenses-in|The Framing Gap: Indirect Prompt-Injection Exfiltration Defeats Surface-Level Defenses in Tool-Using Agents]]

## What this builds on

- [[provenance-checked-tool-parameters-outlast-prompt-and-intent-defenses|Provenance-checked tool parameters outlast prompt and intent defenses]]
