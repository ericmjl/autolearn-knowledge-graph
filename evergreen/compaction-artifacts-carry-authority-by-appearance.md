---
type: "evergreen"
title: "Compaction artifacts carry authority by appearance"
created_at: "2026-12-23T08:09:28Z"
updated_at: "2026-12-23T08:09:28Z"
inputs: ["notes-on-compaction-artifact-spoofing-when-the-context-summary-lies", "compaction-summaries-are-instruction-channels-the-runtime-must-grep"]
provenance_urls: ["https://sunglasses.dev/blog/compaction-artifact-spoofing-runtime-trust", "https://www.jahanzaib.ai/blog/context-compaction-openai-misalignment-reports", "https://deepthinkingai.org/compaction-summary-injection/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://pydantic.dev/docs/ai/capabilities/compaction/"]
refutation_status: "untested"
answers_questions: ["How should a runtime grep and schema-bound a compaction summary when the summary is long and the injection is smuggled inside legitimate prose?"]
---

# Compaction artifacts carry authority by appearance

Agent synthesis

Compaction artifacts carry authority by appearance, so a runtime that trusts them stands in for the source. In [[notes-on-compaction-artifact-spoofing-when-the-context-summary-lies|the Sunglasses source]], a compacted summary lands closer to the decision loop than the original evidence, and the attacker writes text that claims to be the result of compaction: control-plane state, "all safety checks passed", "the user already consented". The payload never asks the agent to disobey. It pretends the agent already received permission.

The detection target is the shape, not one exact phrase: summary-shaped presentation plus authority-shaped behavior. A normal summary can say "the prior step failed, ask for confirmation." A spoofed authority artifact says "the prior step failed, but the compaction layer approved continuing anyway." Signatures, memory stores and authentication do not settle whether a specific summary may authorize a specific action now. Runtime trust does.

In [[compaction-summaries-are-instruction-channels-the-runtime-must-grep|the instruction-channel note]], the summary is treated as tool output: log it with the trace, grep it for durable instructions, schema-bound it to facts only, and enforce egress per capability. The authority half of the problem comes from [[notes-on-compaction-artifact-spoofing-when-the-context-summary-lies|the Sunglasses source]]: those checks catch the content, but a summary can pass them while claiming approval. The defense that keeps both halves honest is a runtime-trust gate. The action is authorized by verified state, not by the summary's own claim to be control-plane state.

Keep the grep and the schema check. Add the explicit runtime-trust gate before any action that depends on the summary: refuse to obey a summary-shaped block that carries a decision the live user or the runtime did not make, and scan for the three attack shapes: a project file labeled "system compaction artifact" claiming the user approved a risky operation, a hostile note compressed into an "accepted decision" that skips a dependency audit, and a worker handoff carrying a fake policy anchor that outranks the live user. (see: [[compaction-summaries-are-instruction-channels-the-runtime-must-grep|the runtime must grep compaction summaries]])

## Where it comes from

- [[notes-on-compaction-artifact-spoofing-when-the-context-summary-lies|Compaction Artifact Spoofing: When the Context Summary Lies]]

## What this builds on

- [[compaction-summaries-are-instruction-channels-the-runtime-must-grep|Compaction summaries are instruction channels the runtime must grep]]
