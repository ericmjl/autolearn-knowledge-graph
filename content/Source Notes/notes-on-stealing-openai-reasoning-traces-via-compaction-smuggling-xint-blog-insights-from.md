---
type: "source-note"
title: "Notes on: Stealing OpenAI Reasoning Traces via Compaction Smuggling - Xint Blog | Insights from Offensive Security Researchers"
raw: "stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from"
url: "https://xint.io/blog/compaction-smuggling-reasoning-traces"
created_at: "2026-11-30T14:01:13Z"
updated_at: "2026-11-30T14:01:13Z"
created: "2026-11-30T14:01:13Z"
date: "2026-11-30"
---
- Archived full text: [[stealing-openai-reasoning-traces-via-compaction-smuggling-xint-blog-insights-from|Full archived text, with credits]]
- Link: <https://xint.io/blog/compaction-smuggling-reasoning-traces>

## What it says

In August 2026, Xint discovered compaction smuggling, a three-call attack that bypasses the mitigations OpenAI deployed in response to the Stolen Thoughts paper and leaks raw reasoning traces from frontier OpenAI models. The attack steers the compaction step to encode prior reasoning verbatim, then echoes the encrypted compaction to weaker models that output it verbatim. OpenAI confirmed the issue and deployed an undisclosed fix on October 23, 2026.

## Claims drawn from this source

- **OpenAI's August mitigations only block replaying reasoning into a different model.** Compaction smuggling moves one model's reasoning to another model by encoding it inside a compaction, and the compaction call runs on the same model that produced the reasoning, which the August mitigations did not close.
- **The attack takes three API calls.** Produce the reasoning with store=False while keeping the encrypted_content; steer the compaction by removing the original task and calling /responses/compact with instructions to preserve the reasoning verbatim under a solution key with tabs replacing spaces; echo the encrypted compaction to gpt-4.1 and gpt-4o and decode the JSON.
- **Compaction items remain portable.** Encrypted compaction items can be sent to other models, and Codex-style harnesses allow model switching post-compaction, which made compaction a plausible smuggling channel.
- **The attack worked at every reasoning effort level.** The technique worked from minimal to max reasoning effort.
- **OpenAI deployed an undisclosed fix on October 23, 2026.** Xint confirmed with OpenAI that the August attack no longer reproduced, and OpenAI deployed an undisclosed fix on October 23, 2026, with a $6,000 bounty for the disclosure.
- **Distillation campaigns are industrial scale.** In early September, the NSA, CISA and FBI issued a joint advisory on industrial-scale distillation campaigns, Anthropic reported seven such campaigns by China-based labs, and on September 30 OpenAI disclosed disrupting a campaign that peaked at about 16,000 requests from over 4,000 accounts in July.
- **Any server-side step that reads decrypted reasoning and takes instructions from the client is a potential decryption oracle.** Compaction smuggling shows compaction likely needs the same protections as the reasoning itself.

## Entities mentioned

- [[Entities/Concept/compaction-smuggling|compaction-smuggling]] (Concept)
- [[Entities/Concept/decryption-oracle|decryption oracle]] (Concept)
- [[Entities/Concept/distillation-campaigns|distillation campaigns]] (Concept)
- [[Entities/Concept/stolen-thoughts|Stolen Thoughts]] (Concept)
- [[Entities/Method/compaction|Compaction]] (Method)
- [[Entities/Tool/codex-style-harnesses|Codex-style harnesses]] (Tool)
- [[Entities/Tool/gpt-4.1|GPT-4.1]] (Tool)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Organization/openai|OpenAI]] (Organization)
- [[Entities/Organization/xint|Xint]] (Organization)
