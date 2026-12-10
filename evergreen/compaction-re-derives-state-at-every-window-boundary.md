---
type: "evergreen"
title: "Compaction re-derives state at every window boundary"
created_at: "2026-12-10T07:16:04Z"
updated_at: "2026-12-10T07:16:04Z"
inputs: ["notes-on-compaction-openai-api", "reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants", "vendor-reasoning-trace-fixes-leave-the-weakness-class-open"]
provenance_urls: ["https://developers.openai.com/api/docs/guides/compaction", "https://developers.openai.com/api/docs/guides/reasoning", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["How do vendors design compaction endpoints so they do not become a decryption oracle for encrypted reasoning traces, and what checks hold when a new server-side step reads the decrypted state?"]
---

# Compaction re-derives state at every window boundary

Agent synthesis

Compaction re-derives state at every window boundary instead of binding it once. The standalone compact endpoint is fully stateless and ZDR-friendly: the caller sends a full context window and receives a new one, and nothing in the window replays as trusted state. The compaction item that carries prior state forward is opaque and not human-interpretable, and the API emits a fresh configuration_update right after the compaction item with the latest explicitly set value for each updated field, so a format-only update preserves an earlier effort change.

The mechanics behind that boundary are specific. Automatic compaction saves developer-added additional_tools declarations in order inside the encrypted item so they survive repeated compaction. The explicit compaction_trigger path does not carry them, so the caller must re-supply tools in the request or append a new developer additional_tools item before the next user message. Hosted MCP servers persist only as a server_label, so the current endpoint and credentials are re-supplied on the next request. The standalone endpoint rejects histories containing configuration_update items, so the caller must strip them, save the latest fields, send the remaining items in their original order, keep the entire returned window, and append one fresh configuration_update with the saved fields before the next user message.

According to [[notes-on-compaction-openai-api|the compaction guide]], the caller re-derives configuration, tools, and MCP credentials at every window boundary instead of replaying a large, trusted blob. That is the same shape named by [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|the reasoning-safeguards note]]: every containment step is a per-call check, and a step that reads decrypted state is a fresh perimeter. A point fix closes the reported path but never the class, according to [[vendor-reasoning-trace-fixes-leave-the-weakness-class-open|the vendor-fix note]], because each new server-side step re-enters the same weakness. Compaction is the concrete instance, not a side note: stateless compaction bounds the oracle risk to the window boundary it re-derives at, not to a class invariant over the encrypted blob.

Build that way: treat every compaction window as a fresh perimeter, keep the opaque item as the only state that crosses the boundary, re-establish configuration, tools, and MCP credentials at each boundary rather than assuming they replay, and retest the surface whenever a new server-side step ships on it.

## Where it comes from

- [[notes-on-compaction-openai-api|Compaction | OpenAI API]]

## What this builds on

- [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]]
- [[vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]]
