---
type: "evergreen"
title: "Stored reasoning traces are secret-bearing artifacts"
created_at: "2026-12-11T10:14:38Z"
updated_at: "2026-12-11T10:14:38Z"
inputs: ["notes-on-stolen-thoughts-how-encrypted-reasoning-traces-leak-secrets", "reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants"]
provenance_urls: ["https://replyant.com/lab/stealing-reasoning-traces/", "https://developers.openai.com/api/docs/guides/reasoning", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["How do per-call containment checks fail against a new server-side step that reads decrypted reasoning?"]
---

# Stored reasoning traces are secret-bearing artifacts

Agent synthesis

Stored reasoning traces are secret-bearing artifacts, not log lines. The API returns the chain of thought as an encrypted, portable envelope, and anyone with a sibling model and an API account can read it back. In [[notes-on-stolen-thoughts-how-encrypted-reasoning-traces-leak-secrets|the Replyant source]], researchers from MATS, the ELLIS Institute Tübingen, the Max Planck Institute, and Snyk recovered the hidden reasoning of frontier models in verbatim plaintext with two API calls, then decoded 315,320 blocks from 6,708 public agent trajectories and recovered 704 distinct artifacts: 62 API keys, 33 passwords, 24 access tokens, 30 personal email addresses, plus names, postal addresses, and internal URLs. 64 of those 704 appeared only inside the hidden traces, so sanitizing the visible transcript protects nothing. The API's reasoning summary is a redacted document, not the source: for some AIME problems Opus 4.8 states the answer before deriving it, and the summary launders that into a clean derivation. Across 120 Codeforces problems the decoded token count tracked the billed thinking-token count along the y=x diagonal, and decoding 10,000 traces of roughly 12,000 tokens costs about $720.

The storage layer is where per-call containment dies. In [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|the per-call safeguards note]], containment is re-derived at every call: family binding, prefix change, identifier change, compaction rejection. None of those checks gates a block that is already sitting in a log, a session share, an eval dataset, or an observability pipeline, so a new server-side step that reads decrypted reasoning re-enters the surface through exactly that gap, by eval replay, session resume, or a human reading the transcript. Session shares and eval fixtures are the standout instances: the retention layer built to keep regression cases is the largest reasoning-trace repository there is.

The fix is a boundary problem and a retention problem at once. Strip reasoning-block keys (thinking, signature, encrypted_content, thought) at the redactor before storage, keep privileged secrets out of context with secret-manager indirection, classify reasoning output as credential-tier data, and fail any CI fixture that carries a reasoning-block key. Monitor for signed-envelope shapes leaving the boundary, scan public footprints for published sessions, and rotate any artifact that ever touched a reasoning trace. Treat any retained full transcript as a credential slot until proven otherwise. Keep secrets out of context so no trace can ever contain their value, sanitize every stored trace at the boundary, and deny eval captures that would turn the regression suite into a trace repository.

## Where it comes from

- [[notes-on-stolen-thoughts-how-encrypted-reasoning-traces-leak-secrets|Stolen Thoughts: How Encrypted Reasoning Traces Leak Secrets]]

## What this builds on

- [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]]
