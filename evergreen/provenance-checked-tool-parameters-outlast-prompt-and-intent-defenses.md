---
type: "evergreen"
title: "Provenance-checked tool parameters outlast prompt and intent defenses"
created_at: "2026-12-17T07:11:02Z"
updated_at: "2026-12-17T07:11:02Z"
inputs: ["notes-on-rope-routed-origin-policy-enforcement-against-indirect-prompt-injection", "runtime-policy-enforcement-moves-prompt-injection-defenses-out-of-the-prompt"]
provenance_urls: ["http://arxiv.org/abs/2608.27496", "https://www.harvey.ai/blog/building-harveys-mcp-policy-engine", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do runtime policy enforcement layers for prompt injection get tested and audited in production, and does Rego-style runtime policy cover cross-agent tool chains?"]
---

# Provenance-checked tool parameters outlast prompt and intent defenses

Agent synthesis

Origin-provenance policy turns indirect prompt injection from an evasion problem into a parameter-checking problem. Prompting or content detection cannot hold against paraphrasing attacks, because the attack only reshapes the wording. According to [[notes-on-rope-routed-origin-policy-enforcement-against-indirect-prompt-injection|the ROPE source]], trust is anchored at the system level: a router reads trusted task input only to set a provenance rule per sensitive tool parameter, an origin labeler records where each piece of content came from using the user's request, platform metadata, and protected record fields as trust anchors, and a deterministic verifier requires each origin-guarded value to match a value in an accepted source before any sensitive tool executes. Provenance is computed independently of the instructions embedded in the content, so paraphrasing cannot move it.

The orchestration-layer defenses in [[runtime-policy-enforcement-moves-prompt-injection-defenses-out-of-the-prompt|the sampled Harvey note]] pin, assess, and check calls before they run. [[notes-on-rope-routed-origin-policy-enforcement-against-indirect-prompt-injection|The ROPE source]] shows what that layer can prove: not just that a call is authorized in general, but that each parameter traces to a source its rule accepts. Against eleven defenses on AgentDojo and AgentDyn under static, adaptive, and long-horizon attacks, ROPE exhibits near-perfect security while compromising far less utility than the best baseline defenses, including defenses that infer user intent or restrict which sources can supply sensitive values. The combination says something neither input alone claims: per-call runtime checks can be made provenance-exact without the utility collapse that intent inference incurs (see: [[runtime-policy-enforcement-moves-prompt-injection-defenses-out-of-the-prompt|runtime policy enforcement moves prompt-injection defenses out of the prompt]]).

Runtime policy layers should move from "is this call allowed" to "where did this parameter come from". Tools that guard direct parameter-to-source matching give that check teeth. Pin the consequential parameters, anchor provenance on protected record fields, and let a deterministic verifier veto rather than prompt the model to comply.

## Where it comes from

- [[notes-on-rope-routed-origin-policy-enforcement-against-indirect-prompt-injection|ROPE: Routed Origin Policy Enforcement against Indirect Prompt Injection]]

## What this builds on

- [[runtime-policy-enforcement-moves-prompt-injection-defenses-out-of-the-prompt|Runtime policy enforcement moves prompt-injection defenses out of the prompt]]
