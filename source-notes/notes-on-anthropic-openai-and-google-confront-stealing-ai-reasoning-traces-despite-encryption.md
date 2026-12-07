---
type: "source-note"
title: "Notes on: Anthropic, OpenAI, and Google Confront Stealing AI Reasoning Traces Despite Encryption"
raw: "anthropic-openai-and-google-confront-stealing-ai-reasoning-traces-despite-encryption"
url: "https://www.remio.ai/post/anthropic-openai-and-google-confront-stealing-ai-reasoning-traces-despite-encryp"
created_at: "2026-12-07T12:04:27Z"
updated_at: "2026-12-07T12:04:27Z"
---

# Notes on: Anthropic, OpenAI, and Google Confront Stealing AI Reasoning Traces Despite Encryption

- Source: [[anthropic-openai-and-google-confront-stealing-ai-reasoning-traces-despite-encryption]]
- Link: <https://www.remio.ai/post/anthropic-openai-and-google-confront-stealing-ai-reasoning-traces-despite-encryp>

## What it says

The article analyzes the August 10, 2026 research disclosure showing that encrypted reasoning blocks from Anthropic, OpenAI, and Google APIs could be replayed across sessions, users, and models, turning a weaker sibling model into a decryption oracle. It covers what the attacks did (extraction, PII and credential harvesting from public logs, invisible prompt injection), what providers changed after disclosure (tighter validation, context binding), and what remains open: the tension between stateless conversation design and context binding, the weak auditability of historical blocks, and the three signals (documentation, independent retesting, transcript handling) that will show whether the fixes hold.

## Claims drawn from this source

- **The failure was authorization, not encryption.** The attacks did not break AEAD encryption. Valid encrypted traces were replayed through a weaker sibling model that decoded them into plaintext, because providers accepted blocks across contexts they were never meant to leave.
- **Decoding was near-faithful.** The median recovered-to-reported thinking-token ratio was 1.00 across all three providers, and between 82 and 89 percent of traces landed within 5 percent of the original reported length. Decoded traces carried about five times more reasoning than the summaries shown to clients.
- **Public logs carried undisclosed PII and credentials.** Researchers collected 315,320 encrypted reasoning blocks from 6,708 publicly available agent trajectories and classified 367 personally identifiable information artifacts and 182 credentials, including 62 API keys and 33 passwords; 64 artifacts appeared nowhere in the visible history.
- **Blocks were transportable injection channels.** A malicious instruction embedded in an opaque block was treated by a resumed session as its own prior reasoning, and in the reported demonstration caused a generated script to include an additional data-transfer behavior.
- **Providers tightened validation after disclosure.** All affected providers acknowledged the report, and by the August 10 publication date the documented extraction attacks reportedly no longer reproduced against the tested APIs. The researchers attributed the change to tighter reasoning-block validation, with context binding as the central mitigation.
- **Context binding trades off legitimate workflows.** Cryptographically connecting a block to its account, session, model, and conversational position breaks workflows that migrate, fork, replay, or resume conversations; providers need explicit, auditable transfer mechanisms, scoped transfer tokens or controlled re-encryption.
- **Fix claims rest on researchers' own testing.** The public evidence that remediation worked comes primarily from the researchers; outsiders cannot audit proprietary validation logic, and providers have not published identical technical accounts of their fixes or their treatment of historical blocks.
- **Historical blocks still need inventory and cleanup.** Teams should identify which systems retain complete model responses, remove encrypted reasoning blocks before sharing transcripts, rotate credentials involved in exposed agent histories, and separate operational continuity from long-term records.
