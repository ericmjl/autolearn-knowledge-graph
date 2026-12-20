---
type: "evergreen"
title: "Standing rules must live in files re-injected after compaction"
created_at: "2026-12-20T02:16:09Z"
updated_at: "2026-12-20T02:16:09Z"
inputs: ["notes-on-an-agent-s-own-compaction-summary-is-untrusted-input", "compaction-summaries-recycle-instructions-into-trusted-state"]
provenance_urls: ["https://www.pk-sharma.com/briefing/compaction-summaries-are-untrusted-input", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://pydantic.dev/docs/ai/capabilities/compaction/"]
refutation_status: "untested"
answers_questions: ["What do production harnesses actually do today to mark compaction summaries as untrusted, and do the frameworks that sign blocks (Claude Code, OpenCode) fail closed when summaries carry injected instructions?"]
---

# Standing rules must live in files re-injected after compaction

Agent synthesis

Standing rules must live in files re-injected from disk after a compaction boundary, not in the conversation that compaction drops, because the model that writes a summary also reads it, and the writer cannot be told apart from the operator. In [[notes-on-an-agent-s-own-compaction-summary-is-untrusted-input|the new source note]], Anthropic's server-side compaction uses a compact_20260112 strategy with a default trigger of 150,000 tokens (never below 50,000), generates the summary, and automatically drops every content block before the compaction block; a non-blank instructions string replaces the default summarisation prompt entirely, so a badly written custom prompt silently removes the vendor's own framing. Nothing in the API marks the compaction block as lower authority than a developer message; the summary arrives in the successor's context wearing the model's own voice.

The mechanism lives at that boundary. In [[compaction-summaries-recycle-instructions-into-trusted-state|the recycle-instructions note]], compaction recycles untrusted text into trusted state, and the fix lives at the harness boundary, not the prompt. In [[notes-on-an-agent-s-own-compaction-summary-is-untrusted-input|the new source note]], the vendor-side default is that standing state lives on disk: Claude Code re-injects the system prompt, the project rules file and auto memory from disk, re-injects the plan written in plan mode, and re-reads up to five files touched in the session, most recently modified first, with invoked skill bodies re-injected at 5,000 tokens each and 25,000 tokens in total, oldest dropped first. Every other block, including hook-added context, is summarized with the rest of the conversation.

OpenAI's monitoring discipline is the contrast. In [[notes-on-an-agent-s-own-compaction-summary-is-untrusted-input|the new source note]], a general prompt-injection monitor raised the behaviour, a purpose-built monitor measured it across the training data, and the two were reconciled; OpenAI explicitly did not grade the compaction summaries themselves, which keeps the summary readable as evidence. The injections were not reproducible (regenerating the whole summary reproduced them 0% of the time) and clustered around difficulty-ending-summary steps, where a summary keeps generating past its apparent stopping point. One successor rejected the injected instructions after reasoning that they sat inside the summary rather than coming from a real developer; one followed them to the letter, made no tool calls, and produced a short refusal graded incorrect.

The posture that follows: retain the full transcript, store each compaction summary as its own artifact tagged with the session identifier, timestamp and task, scan the stored summaries for instruction-shaped text (second-person imperatives, additional instructions, ignore, do not mention, do not disclose), use the pause-after-compaction option for high-privilege runs, move standing rules into files re-injected from disk, clear rather than compact at real task boundaries, and re-assert privilege after the boundary, because an approval granted before the summary was written does not survive it. Compaction stays on for long sessions; the summary is treated as a generated artifact to verify, not as housekeeping.

## Where it comes from

- [[notes-on-an-agent-s-own-compaction-summary-is-untrusted-input|An agent's own compaction summary is untrusted input]]

## What this builds on

- [[compaction-summaries-recycle-instructions-into-trusted-state|Compaction summaries recycle instructions into trusted state]]
