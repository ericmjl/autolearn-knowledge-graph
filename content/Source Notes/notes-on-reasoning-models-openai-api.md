---
type: "source-note"
title: "Notes on: Reasoning models | OpenAI API"
raw: "reasoning-models-openai-api"
url: "https://developers.openai.com/api/docs/guides/reasoning"
created_at: "2026-12-02T22:03:09Z"
updated_at: "2026-12-02T22:03:09Z"
created: "2026-12-02T22:03:09Z"
date: "2026-12-02"
---
- Archived full text: [[reasoning-models-openai-api|Full archived text, with credits]]
- Link: <https://developers.openai.com/api/docs/guides/reasoning>

## What it says

OpenAI's guide to reasoning models in the Responses API, documenting the reasoning surface the rest of the harness interacts with: internal reasoning tokens that are hidden but billed, effort and mode selection, persisted reasoning across calls, the safeguards that keep encrypted reasoning portable state from leaking, and the rules that keep long conversations coherent. The guide treats reasoning as opaque state that is deliberately not human-readable, extended across calls only within tightly scoped boundaries, and removed whenever the boundaries are crossed.

## Claims drawn from this source

- **Reasoning tokens occupy context and are billed as output tokens.** Reasoning models introduce reasoning tokens in addition to input and output tokens; they are not visible via the API but still occupy space in the model's context window and are billed as output tokens.
- **Persisted reasoning is reused only within the same model family.** Persisted reasoning can be reused only within the same model family: gpt-5.6-sol, gpt-5.6-terra and gpt-5.6-luna can reuse each other's reasoning, but reasoning does not carry between the GPT-5.6 and GPT-5.5 families. When you switch model families, the API omits incompatible reasoning from the model's context even when reasoning.context is all_turns.
- **Reasoning items are removed when boundaries are crossed.** The API removes reasoning items if you switch model families, downgrade to a less capable model, or switch organizations or users mid-conversation, as safeguards against distillation; starting with 6.2, reasoning items with a changed safety_identifier or a modified conversation prefix are also removed.
- **Stateless mode carries encrypted reasoning only as ciphertext.** When you create a response in stateless mode (store is false or the organization uses Zero Data Retention), reasoning items in the output array include an encrypted_content property containing encrypted reasoning tokens that you can pass to future calls; replay requires keeping every output item and the original order.
- **Reasoning context mode decides what earlier reasoning the model renders.** GPT-5.6 models default to all_turns and render available reasoning from earlier turns; earlier models default to current_turn. all_turns has an effect only when the request has access to earlier response items, through previous_response_id, a conversation, or manual replay of the complete history.
- **Separate compaction endpoints reject histories containing config updates.** Configuration updates change reasoning effort mid-conversation while leaving the request-level reasoning.effort unchanged; automatic compaction through context_management emits a fresh update after the compaction item, while automatic truncation and the standalone /responses/compact endpoint still reject histories containing updates. Explicit compaction via a compaction_trigger item is followed by a fresh configuration_update before the next user message.
- **Reasoning helps but costs more; pro mode bills aggregated model work at standard rates.** GPT-5.6 and GPT-6 models support standard and pro reasoning modes; pro aggregates the model work to produce the final answer and bills those tokens at the selected model's standard rates, increasing token usage and cost. Lower effort favors speed and lower token usage while higher effort produces higher-quality responses.
- **Reserve at least 25,000 tokens for reasoning and outputs.** OpenAI recommends reserving at least 25,000 tokens for reasoning and outputs when experimenting with reasoning models; if generated tokens reach the context limit or max_output_tokens, the response arrives with status incomplete and reason max_output_tokens, possibly before any visible output.

## Entities mentioned

- [[Entities/Concept/all_turns|all_turns]] (Concept)
- [[Entities/Concept/automatic-truncation|automatic truncation]] (Concept)
- [[Entities/Concept/encrypted_content|encrypted_content]] (Concept)
- [[Entities/Concept/persisted-reasoning|persisted reasoning]] (Concept)
- [[Entities/Concept/pro-mode|pro mode]] (Concept)
- [[Entities/Concept/reasoning-tokens|reasoning tokens]] (Concept)
- [[Entities/Concept/same-model-family|same model family]] (Concept)
- [[Entities/Concept/stateless-mode|stateless mode]] (Concept)
- [[Entities/Method/compaction|Compaction]] (Method)
- [[Entities/Tool/context_management|context_management]] (Tool)
- [[Entities/Tool/gpt-5.5|GPT-5.5]] (Tool)
- [[Entities/Tool/gpt-5.6|GPT-5.6]] (Tool)
