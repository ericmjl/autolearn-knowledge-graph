---
type: "source-note"
title: "Notes on: Stolen Thoughts: How Encrypted Reasoning Traces Leak Secrets"
raw: "stolen-thoughts-how-encrypted-reasoning-traces-leak-secrets"
url: "https://replyant.com/lab/stealing-reasoning-traces/"
created_at: "2026-12-11T10:04:32Z"
updated_at: "2026-12-11T10:04:32Z"
---

# Notes on: Stolen Thoughts: How Encrypted Reasoning Traces Leak Secrets

- Source: [[stolen-thoughts-how-encrypted-reasoning-traces-leak-secrets]]
- Link: <https://replyant.com/lab/stealing-reasoning-traces/>

## What it says

Replyant's Elena Marsh reports a Stolen Thoughts research result (arXiv:2608.09867) from MATS, the ELLIS Institute Tübingen, the Max Planck Institute, and Snyk: concealed-reasoning blocks shipped by major providers are portable artifacts, not confidentiality boundaries. Two API calls let researchers decode a frontier-model trace in verbatim plaintext via a jailbroken weaker sibling, and across 6,708 public trajectories they recovered 315,320 reasoning blocks and 704 distinct privacy artifacts, 64 of which existed only inside the hidden traces. The piece lays out five defenses: secrets never enter context, sanitize stored traces at the boundary, treat reasoning output as credential-tier data, monitor for trace exfiltration, and strip reasoning from eval and observability retention.

## Claims drawn from this source

- **Two API calls recover a frontier-model reasoning trace in verbatim plaintext.** Call one returns a signed reasoning block (e.g. OpenAI's reasoning.encrypted_content); call two replays it into a cheaper, less-guarded sibling (a claude-opus-4-8 trace decoded by claude-haiku-4-5) and asks it to read the block out loud.
- **Signed blocks are portable across sessions, users, and models in a family.** Blocks are encrypted under key material shared across an entire model family, and the stateless API must accept blocks from any session, user, or model. An injection channel exists: a payload embedded in a crafted trace executes in the victim's session as its own prior thought.
- **A public-trace sweep recovered 315,320 reasoning blocks and 704 distinct artifacts.** Across 6,708 GitHub/Hugging Face trajectories from Claude, GPT, and Gemini models, the researchers decoded 315,320 blocks, then restricted to genuine user sessions and recovered 704 distinct privacy artifacts: 62 API keys, 33 passwords, 24 access tokens, 30 personal email addresses, plus names, postal addresses, and internal URLs.
- **64 of the 704 artifacts existed only inside the hidden reasoning blocks.** 64 secrets appeared exclusively in the hidden traces, never in the visible session text. Sanitizing the transcript is useless because the reasoning that referenced the key while deciding how to redact it ships unredacted.
- **Extraction is a mirror, not a paraphrase.** Across 120 Codeforces problems, the decoded trace's token count tracks the billed thinking-token count along the y=x diagonal for all three providers, up to the API's ~12,000-token generation limit. Decoding 10,000 traces of roughly 12,000 tokens costs about $720 at current API pricing.
- **The system summary diverges from the trace.** The API's reasoning summary launders the actual chain of thought: for some AIME problems Opus 4.8 states the answer before deriving it, and the summary renders that as a clean derivation, so the summary is a redacted document, not the source.
- **Stored traces are the biggest exposure and eval datasets are the largest repository.** Session shares, app logs, eval datasets, observability pipelines, MCP middleware, and memory stores all persist signed blocks. Eval datasets store full transcripts for regression testing, which makes the CI/CD retention layer the largest reasoning-trace repository.
- **Five defenses: never put secrets in context, strip trace keys at the boundary, treat reasoning as sensitive data, monitor exfiltration, strip reasoning from eval retention.** Secret-manager indirection keeps keys referenced, never inlined; a structural redactor (Anthropic thinking/signature, OpenAI encrypted_content, Google thought) runs before storage; CI should fail any captured fixture containing a reasoning-block key; and public-footprint scans should rotate any 62-class artifacts that leaked.
