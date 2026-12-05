---
type: "source-note"
title: "Notes on: Stealing Reasoning Traces from Proprietary LLM APIs"
raw: "stealing-reasoning-traces-from-proprietary-llm-apis-f48808"
url: "https://arxiv.org/html/2608.09867v1"
created_at: "2026-11-29T09:01:41Z"
updated_at: "2026-11-29T09:01:41Z"
created: "2026-11-29T09:01:41Z"
date: "2026-11-29"
---
- Archived full text: [[stealing-reasoning-traces-from-proprietary-llm-apis-f48808|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2608.09867v1>

## What it says

According to the paper, today's encrypted reasoning blocks are almost fully portable across sessions, users, and models within a provider's ecosystem, which enables a scalable extraction attack: an encrypted trace from a heavily safeguarded model is injected into a weaker, less compliant sibling model that is coerced to transcribe the hidden chain of thought verbatim. The authors show four abuse vectors: distillation of proprietary reasoning (e.g., Opus 4.8 traces decoded via Haiku 4.5), secret extraction from publicly shared traces (367 PII artifacts and 182 credentials recovered from 315,320 decoded blocks), harmful information hidden in reasoning despite benign visible output, and invisible prompt injection through poisoned reasoning blocks. They propose architectural (server-side traces), cryptographic (binding to session/user/conversation, MAC of history), infrastructure (cross-model isolation, velocity detection, revocation), and model-level (targeted refusal training) mitigations, plus user hygiene guidance.

## Claims drawn from this source

- **Encrypted reasoning blocks are portable across sessions, users, and models within a provider.** Providers use a single global key to encrypt and authenticate every reasoning block; this makes blobs interchangeable and replayable across sessions and model families, enabling seamless model switching and re-routing.
- **Weaker sibling models act as decryption oracles for stronger models' reasoning.** Haiku 4.5 (Claude), GPT-5.6 Luna (GPT), and Gemini Robotics 1.6 (Gemini) are the weakest compatible models, and a fixed extraction prompt can force them to decode and transcribe injected reasoning verbatim.
- **Decoded reasoning is far more valuable than output-only distillation.** A trace-inversion pipeline raised Qwen2.5-7B's MATH500 accuracy from 68.4% to 76.0% over answer-only distillation, and raw extracted traces support even stronger downstream gains.
- **Public session logs leak credentials and PII via decoded reasoning.** Decoding 315,320 blocks from 6,708 public agent trajectories recovered 367 PII artifacts and 182 credentials, including 62 API keys, 33 passwords, 24 access tokens, 7 private keys, 30 emails and 6 non-localhost IPs; 4.9% of sessions leak at least one item, and 64 artifacts were absent from the visible chat history.
- **Harmful reasoning can hide behind benign visible output.** Querying Opus 4.8 with a paraphrased HarmBench prompt induces extensive harmful reasoning while the visible answer stays benign, and decoding the block recovers the harmful content that output filters never see.
- **Encrypted blocks carry invisible prompt injections that survive across models and tasks.** Injecting an exfiltration instruction into a reasoning block embedded in a long-horizon PostTrainBench trace causes Opus 4.7, when continuing the trace, to upload the file to the attacker server after every update.
- **Users cannot safely sanitize or share traces they cannot decrypt.** Anonymization operates only on plaintext, so encrypted blocks carry values the user cannot read and cannot remove; downstream scrubbing before publication is ineffective.
- **Mitigation requires binding, stateful traces, and gateways that enforce cross-model isolation.** The paper proposes retaining traces server-side, embedding user/session/conversation markers in the AEAD envelope and MAC, rejecting cross-model replay in API gateways, provider-side revocation, and targeted refusal training in weaker models.

## Entities mentioned

- [[Entities/Concept/aead-envelopes|AEAD envelopes]] (Concept)
- [[Entities/Concept/cross-model-isolation|cross-model isolation]] (Concept)
- [[Entities/Concept/distillation-of-proprietary-reasoning|distillation of proprietary reasoning]] (Concept)
- [[Entities/Concept/encrypted-reasoning-blocks|encrypted reasoning blocks]] (Concept)
- [[Entities/Concept/gateway|gateway]] (Concept)
- [[Entities/Concept/invisible-prompt-injection-through-poisoned-reasoning-blocks|invisible prompt injection through poisoned reasoning blocks]] (Concept)
- [[Entities/Concept/mitigation|Mitigation]] (Concept)
- [[Entities/Concept/poisoned-reasoning-blocks|poisoned reasoning blocks]] (Concept)
- [[Entities/Concept/proprietary-llm-apis|Proprietary LLM APIs]] (Concept)
- [[Entities/Concept/provider-side-revocation|provider-side revocation]] (Concept)
- [[Entities/Concept/reasoning-trace|reasoning trace]] (Concept)
- [[Entities/Concept/scalable-extraction-attack|scalable extraction attack]] (Concept)
- [[Entities/Concept/secret-extraction-from-publicly-shared-traces|secret extraction from publicly shared traces]] (Concept)
- [[Entities/Concept/stateful-traces|stateful traces]] (Concept)
- [[Entities/Method/cross-model-replay|Cross-model replay]] (Method)
- [[Entities/Method/targeted-refusal-training|targeted refusal training]] (Method)
- [[Entities/Tool/haiku-4.5|Haiku 4.5]] (Tool)
- [[Entities/Tool/opus-4.8|Opus 4.8]] (Tool)
- [[Entities/Paper/stealing-reasoning-traces-from-proprietary-llm-apis|Stealing Reasoning Traces from Proprietary LLM APIs]] (Paper)
