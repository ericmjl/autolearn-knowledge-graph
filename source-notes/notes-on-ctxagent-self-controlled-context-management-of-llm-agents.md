---
type: "source-note"
title: "Notes on: CTXAgent Self-Controlled Context Management of LLM Agents"
raw: "ctxagent-self-controlled-context-management-of-llm-agents"
url: "https://arxiv.org/html/2610.34425"
created_at: "2026-12-12T11:07:08Z"
updated_at: "2026-12-12T11:07:08Z"
---

# Notes on: CTXAgent Self-Controlled Context Management of LLM Agents

- Source: [[ctxagent-self-controlled-context-management-of-llm-agents]]
- Link: <https://arxiv.org/html/2610.34425>

## What it says

The authors ask whether models can manage their own context in long agentic coding sessions. Seven frontier models receive the same one-paragraph guidance and two context tools (compact_context for task boundaries, curate_context for smaller clutter), run once with and once without the tools on sessions of 35-212 turns that interleave coding exercises, SciCode problems, SWE-bench Pro and Terminal-Bench 4.0 tasks with planted facts, ephemeral observations and standing rules. Under the identical instruction, models behave very differently: most strong models compact and curate regularly and keep live context mostly below 100k tokens while scores hold, but the gain is model-dependent. Claude Opus 5.5 and GPT-6.1 Sol gain consistently (16-58% session cost reduction), Sonnet acts in only one of three sessions, Haiku and Muse Wonder never compact, and Sol writes 2.4x the output tokens of Codex per session, which eats the cost win. ctxagent with Opus 5.5 matches Claude Code success at 34% lower cost than its explicit 200k-window configuration and 49% lower than its default.

## Claims drawn from this source

- **Strong models compact far earlier than a threshold harness would.** Opus, Sol and Astra compact at around 50k-80k tokens, around a third of the occupancy at which Claude Code or Codex would cut, without a context window to choose.
- **Opus 5.5 matches Claude Code success at roughly a third to a half less cost.** With the same model behind a logging proxy, ctxagent with Opus 5.5 never exceeded 80k tokens on mixed sessions, compacted 3-4 times at task boundaries with 1-2k-token hand-off summaries, and cost 34% below the cheapest tested Claude Code setting and 49% below its default at the same number of model requests (233 vs 228).
- **Only two of seven models gain consistently from self-managed context.** Opus 5.5 and Sol 6.1 reduce session cost by 16-58% in both mixed and hard settings, losing only a few percent of score on mixed sessions and improving on hard ones. Sonnet acts in one session of three, Haiku and Muse Wonder never call compact_context in six sessions, and Astra and Fable 5.1 are mixed (Astra loses 5 of 80 SciCode steps, Fable loses 11% of hard-session score).
- **Compaction invalidates the cache from the cut, so curate-heavy models can lose their savings.** Haiku uses only curate calls, invalidating parts of the cache with each call, and the two effects cancel (ratio 0.99). Muse Wonder costs 20% more than the arm B baseline, with a bill dominated by provider-side cache misses that occur with no rewrite at all.
- **Output-token growth can erase the cost win.** Sol 6.1 compacts about eight times per mixed session at 45-96k tokens and issues 20% more requests, writing 2.4x the output tokens of Codex, with very long hand-off summaries; on the marathon it produces 5x the output tokens of Codex and costs $26.29 against $12.14.
- **The mechanism is a prompt-only policy with no training.** ctxagent gives the model two tools (compact_context and curate_context) plus one short paragraph of guidance, and the engine appends a one-line review hint every 25 tool batches or after 20k new tokens, without acting on it. The guidance says facts the user stated and standing instructions must survive both tools; every rewrite invalidates the prompt cache from the cut, so rewriting after every step is to be avoided.
- **The threshold harness and the self-managed harness agree on task success.** Across all sessions, the harnesses kept every planted fact and ephemeral observation except one (OpenCode lost it with Opus on a hard session), and standing instructions were followed in more than 99% of mixed-session replies and 74-99% of hard-session replies. The main between-harness difference is cost.
