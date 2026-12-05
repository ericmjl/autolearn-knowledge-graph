---
type: "source-note"
title: "Notes on: Tuning the harness, not the model: a Nemotron 3 Ultra playbook"
raw: "tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook"
url: "https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook"
created_at: "2026-12-03T04:01:54Z"
updated_at: "2026-12-03T04:01:54Z"
created: "2026-12-03T04:01:54Z"
date: "2026-12-03"
---
- Archived full text: [[tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|Full archived text, with credits]]
- Link: <https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook>

## What it says

LangChain and the Nemotron Coalition tuned the harness around Nemotron 3 Ultra (open model), keeping the weights fixed and changing only the system prompt, tool descriptions, and middleware. A trace-driven loop (evaluate, observe, diagnose, engineer, re-evaluate) promoted changes only if they repeated across trials and regressed nothing. Best run reached 0.86 on the Deep Agents suite, near Opus 4.8's best of 0.87, at about 10x lower cost per run (~$4.48 vs ~$43.48) with latency parity. Wins came from short single-purpose prompt blocks, placement-aware context injection (the same words in a tool result worked where they did nothing in the tool description), middleware for enforcement and in-band guidance, and explicit compaction guidance that cleared the summarization gap. Failures that stay flat across every harness change point to post-training, not scaffolding.

## Claims drawn from this source

- **Harness tuning nearly matches frontier models at a fraction of the cost.** With the model fixed and only the harness tuned, Nemotron 3 Ultra went from a no-profile baseline of about 0.80 to about 0.84 on a typical run and 0.86 best, nearly matching Opus 4.8's best of 0.87 (Opus typically about 0.86). At matched best-run quality, the tuned open model ran roughly 10x cheaper per run (about $4.48 vs $43.48 on the full suite) with median latency at parity (~10s per test); the advantage holds from 3x to 10x depending on precision and prompt caching.
- **Evals are the training data for harness work.** Tuning always starts with evals, which serve as the learning signal for every harness change. A change earns its place only if it repeats across trials and regressed nothing else, and a candidate starts on a small, cheap screen (kept representative to avoid regressing tasks the slice does not touch) and only earns a broader expensive run once it proves out.
- **Harness fit matters more than most people expect.** A matched harness lets the model spend its capability on the work; a mismatched one makes it fight the scaffolding, re-asking for details it already has, stopping early, or looping. On Terminal-Bench 2.0 the team took gpt-5.2-codex from 52.8 to 66.5 without touching the model, and per-model harness profiles improved a curated subset of tau2-bench by 10 to 20 points by conforming to prompting guides. Generation settings stayed at vendor-recommended defaults throughout.
- **Placement of a rule changes whether it works.** Broad rewrites wash out; short single-purpose blocks aimed at one observed failure earn their place. The keep-reading rule (when a file read comes back full page, assume there is more and keep reading) did nothing in the read_file tool description, but moved the same words unchanged into the tool result and it worked, because it appeared right next to the data. Nemotron responded most reliably to guidance delivered as a message in the conversation at the point of need rather than a standing rule in the system prompt, so middleware injected plan-then-review-plan messages.
- **Tuning fixed compaction guidance, the largest summarization headroom.** Without a profile the harness gave no compaction guidance, so runs either skipped compaction when moving to a new large task or answered from the summarized conversation instead of reading the offloaded history file. The profile adds explicit compaction guidance that nudges the model towards proper compaction behavior, and summarization was cleared entirely.
- **Keep behavior-class fixes, not benchmark tricks.** A good lever fires on a real condition, say any file read that returns a full page, the way a well-built tool already would, with no knowledge of the specific tests. One change was thrown out because it leaned on a phrase from a single eval, flattering the score without teaching anything about the next agent.
- **Harness tuning has a ceiling.** It is the right tool when the failure comes from the scaffolding: how the model is prompted, how its tools are described, how results, retries, and loops are handled. When a failure stays flat through every harness change, it lives in the weights and the fix is post-training. Conversation held a flat line (long-horizon backend state across a long multi-turn task), pointing past the harness.
- **Core improvements and profile configuration are different things.** The keep-reading notice is a core harness improvement that fires on any full-page read and belongs in the harness for everyone, while delivering Nemotron's guidance in-band rather than in the system prompt is profile configuration. The discipline is pushing each change as far toward core as it honestly goes.

## Entities mentioned

- [[Entities/Concept/post-training|post-training]] (Concept)
- [[Entities/Concept/scaffolding|scaffolding]] (Concept)
- [[Entities/Tool/gpt-5.2-codex|gpt-5.2-codex]] (Tool)
- [[Entities/Tool/nemotron-3-ultra|Nemotron 3 Ultra]] (Tool)
- [[Entities/Tool/opus-4.8|Opus 4.8]] (Tool)
- [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] (Dataset)
- [[Entities/Organization/langchain|LangChain]] (Organization)
