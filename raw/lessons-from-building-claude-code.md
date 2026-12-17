---
type: "raw-source"
title: "Lessons from Building Claude Code"
url: "https://madkangyu.github.io/prompt-caching-slides/"
url_aliases: []
url_sha256: "27dd000566043af6"
fetched_at: "2026-12-17T19:02:16Z"
fetch_status: "ok"
added: "2026-12-17T19:02:16Z"
---

# Lessons from Building Claude Code

- What this is: Web page from madkangyu.github.io, by Thariq Shafi · Claude Code Team @ Anthropic, dated 2026-01-01.
- Topics it supports: [[Loop engineering]]
- Why you kept it: How production teams monitor and alert on prompt-cache hit-rate drops in agent prefixes?
- Link: <https://madkangyu.github.io/prompt-caching-slides/>

---

// anthropic engineering · feb 2026
Prompt Caching Is Everything
Thariq Shafi · Claude Code Team @ Anthropic
01 — the problem
02 — mechanics
start → cache_control breakpoint
03 — architecture
Static first, dynamic last — maximize shared prefix
04 — lesson
Update system prompt with new info (time, file changes)
→ Invalidates entire cache prefix
Send system message in next conversation turn
→ Cache prefix survives intact
05 — lesson
06 — design pattern
Swap to read-only toolset
→ Cache break! 💥
EnterPlanMode / ExitPlanMode are callable tools
→ Tool definitions never change
07 — design pattern
defer_loading: true
08 — design pattern
Different system prompt, no tools → pays full price for entire history
Same prefix (prompt + tools + history) → append compaction as final message
09 — economics
Claude Sonnet — per million tokens
$0.60/turn × 50 turns = $30.00
$0.06/turn × 50 turns = $3.60
10 — independent validation
"KV-cache hit rate is the single most important metric for a production-stage AI agent" — Peak Ji, Manus founder
// conclusion
