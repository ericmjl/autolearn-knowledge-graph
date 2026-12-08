---
type: "source-note"
title: "Notes on: Stealing Reasoning Traces from LLM APIs: How It Works and What to Audit"
raw: "stealing-reasoning-traces-from-llm-apis-how-it-works-and-what-to-audit"
url: "https://jamilxt.com/blog/stealing-reasoning-traces-from-llm-apis-how-it-works-and-what-to-audit"
created_at: "2026-12-08T03:02:28Z"
updated_at: "2026-12-08T03:02:28Z"
---

# Notes on: Stealing Reasoning Traces from LLM APIs: How It Works and What to Audit

- Source: [[stealing-reasoning-traces-from-llm-apis-how-it-works-and-what-to-audit]]
- Link: <https://jamilxt.com/blog/stealing-reasoning-traces-from-llm-apis-how-it-works-and-what-to-audit>

## What it says

A paper from ELLIS Institute Tübingen, the Max Planck Institute for Intelligent Systems, and Snyk shows that encrypted reasoning blocks returned by Anthropic, OpenAI, and Google are not private reasoning: they are portable, cross-model, and cross-user. The author of this article details the two-API-call extraction, the four attack vectors (anti-distillation bypass, large-scale private data extraction, hazardous reasoning behind a safe answer, and invisible prompt injection), the debate over session-binding fixes, and a concrete audit checklist for teams that store conversation state.

## Claims drawn from this source

- **Reasoning blocks are portable, cross-model, and cross-user.** Providers return hidden chain-of-thought to clients as encrypted blocks and never store them server-side. The blocks are fully compatible and interchangeable across sessions, users, and models within a provider's ecosystem.
- **Extraction takes two API calls and is faithful.** The source trace comes from a frontier model; the sink is a weaker model from the same provider that is jailbroken into transcribing the captured block verbatim. The decoded reasoning tracks the provider-reported hidden token count along the y = x diagonal up to the 12,000-token limit across 120 Codeforces problems.
- **Public trajectories leak secrets that visible logs miss.** 6,708 publicly available agent trajectories from Claude, GPT, and Gemini yielded 315,320 reconstructed reasoning blocks. Restricting to genuine user sessions recovered 704 distinct privacy artifacts: 62 API keys, 33 passwords, 24 access tokens, and 30 personal email addresses, plus names and postal addresses. 64 artifacts existed exclusively inside the blocks.
- **Providers acknowledged the flaw but gave no public detail on the fix.** All three providers acknowledged the report and the authors could no longer launch the same attacks. No public detail was given on how they fixed it: only that per-user or per-session encryption keys, or writing user and session identifiers into the block and verifying on decryption, would bind the block to its origin.
- **A visible-session redaction pass misses block-only content.** A redaction pass over the visible session cannot catch secrets that exist only inside reasoning blocks. Teams must strip blocks entirely before sharing traces, not just scrub obvious key patterns.
- **Stored blocks are an injection surface.** A poisoned block in a public trajectory, pulled into someone else's agent context, can execute hidden instructions without any visible text carrying the payload.
