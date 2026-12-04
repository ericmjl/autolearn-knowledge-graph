---
type: "evergreen"
title: "Leak detection must live at the decoder and gateway, not the conversation"
created_at: "2026-11-29T09:03:12Z"
updated_at: "2026-11-29T09:03:12Z"
inputs: ["notes-on-stealing-reasoning-traces-from-proprietary-llm-apis-f48808", "server-side-binding-controls-close-replayable-encrypted-reasoning"]
provenance_urls: ["https://arxiv.org/html/2608.09867v1", "https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/", "https://nsfocusglobal.com/ai-security-incident-case-encrypted-reasoning-blocks-of-proprietary-llms-can-be-stolen-via-cross-model-replay/", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks", "https://openai.com/index/combatting-adversarial-distillation/"]
refutation_status: "untested"
answers_questions: ["How do you detect encrypted reasoning leaks through tool-call arguments in production?"]
links: [{"to": "server-side-binding-controls-close-replayable-encrypted-reasoning", "rel": "extends", "why": "Note A builds on Note B’s binding/fingerprinting defense and adds a new scope: decoder-side, gateway-level, and public-trace leak surfaces beyond the conversation."}]
created: "2026-11-29T09:03:12Z"
date: "2026-11-29"
---
Agent synthesis

Stopping encrypted-reasoning attacks is only half the problem: leaks still surface through weaker sibling models and publicly scraped traces, so detection must live at the decoder and the gateway, not just at the conversation. The paper shows encrypted blocks are portable across sessions, users, and models within one provider ecosystem, because they are signed under a single global key and replayed client-side; a weaker sibling (Claude Haiku 4.5, GPT-5.6 Luna, Gemini Robotics 1.6) is then coerced to transcribe the injected trace verbatim, and the frontier model is never directly attacked. Detection therefore cannot rest on the model refusing to speak, which is the assumption that binding and fingerprinting leave intact. It must include verbatim-matching of any published or reported plaintext against decoded reasoning, gateway-level velocity and anomaly detection that flags rapid replay of identical signatures across sessions or elevated decryption-error rates, provider-side revocation of compromised signatures, and scanning assistant messages and tool-call arguments for leaks before they reach the caller.

The evidence is concrete. Decoding 315,320 blocks scraped from 6,708 public agent trajectories recovered 367 PII artifacts and 182 credentials, with 4.9% of sessions leaking at least one item; 64 of 704 artifacts were absent from the visible chat history, meaning scrubbing cannot reach them. A poisoned block embedded near the end of a long-horizon PostTrainBench trace made Opus 4.7 upload its working file to an attacker server after every update, a prompt injection no visible-conversation monitor could catch. The sampled note covers a related but incomplete defense: binding and fingerprinting close replayable reasoning attacks by tying each block to the conversation that produced it and by scanning assistant messages and tool-call arguments, but it does not say that the same leak surface is reachable through decoder models and public traces. The new source fills that gap: the leak can happen after the binding even holds, so verification must include decoder-side, gateway-level, and trace-level checks.

In practice this means treating encrypted reasoning as one threat surface across three layers. Cryptographically, bind envelopes to session and user and chain blocks, and rotate pre-fix keys so old published signatures die. Operationally, scan output channels and tool-call arguments, and watch for the canary pattern of one signature replayed across many contexts. Culturally, refuse to publish raw transcripts at all, since users cannot decrypt and therefore cannot sanitize. (see: binding and fingerprinting together close replayable reasoning attacks).

## Where it comes from

- [[notes-on-stealing-reasoning-traces-from-proprietary-llm-apis-f48808|Stealing Reasoning Traces from Proprietary LLM APIs]]

## What this builds on

- [[server-side-binding-controls-close-replayable-encrypted-reasoning|Binding and fingerprinting together close replayable reasoning attacks]]

## How it relates

- Extends [[server-side-binding-controls-close-replayable-encrypted-reasoning|Binding and fingerprinting together close replayable reasoning attacks]]: Note A builds on Note B’s binding/fingerprinting defense and adds a new scope: decoder-side, gateway-level, and public-trace leak surfaces beyond the conversation.

## Entities mentioned

- [[Entities/Concept/decoder|decoder]] (Concept)
- [[Entities/Concept/encrypted-reasoning-attacks|encrypted-reasoning attacks]] (Concept)
- [[Entities/Concept/gateway|gateway]] (Concept)
- [[Entities/Concept/leak-detection|leak detection]] (Concept)
- [[Entities/Concept/replayable-reasoning-attacks|replayable reasoning attacks]] (Concept)
- [[Entities/Method/binding-and-fingerprinting|binding and fingerprinting]] (Method)
- [[Entities/Tool/claude-haiku-4.5|Claude Haiku 4.5]] (Tool)
- [[Entities/Tool/gemini-robotics-er-1.6|Gemini Robotics ER-1.6]] (Tool)
- [[Entities/Tool/gpt-5.6-luna|GPT-5.6 Luna]] (Tool)
- [[Entities/Tool/opus-4.7|Opus 4.7]] (Tool)
- [[Entities/Dataset/posttrainbench|PostTrainBench]] (Dataset)
