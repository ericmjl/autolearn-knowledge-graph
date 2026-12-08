---
type: "source-note"
title: "Notes on: The Blind Spot Problem: When Your Agent Reports Success But Processes Nothing"
raw: "the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing"
url: "https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co"
created_at: "2026-12-08T19:01:56Z"
updated_at: "2026-12-08T19:01:56Z"
---

# Notes on: The Blind Spot Problem: When Your Agent Reports Success But Processes Nothing

- Source: [[the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing]]
- Link: <https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co>

## What it says

Wu Long reports four silent-failure patterns where an agent reports success but did nothing. OpenClaw verifies that operations were attempted, not that they produced correct results, and each failure cascades without an error and without a warning. The image fallback silently routes to a read-tool parse of a JPEG, usageMetadata maps to zero tokens across every Gemini call, session-scoped tool-call ID counters collide in multi-user group chats, and MS Teams attachments come back empty with a valid token and HTTP 200. Crashes are loud; silent success is not, and compounds. The fix is to verify content and routing decisions, treat zero as suspicious, and build verification into the agent loop itself.

## Claims drawn from this source

- **Agents verify that operations were attempted, not that they produced correct results.** Issue #51857 pulls together four separate community reports: OpenClaw and most agent frameworks verify that operations were attempted, not that they produced correct results, a verification gap worse than crashes because crashes are loud.
- **A null vision fallback silently degrades image handling.** With no imageModel configured, the image-routing path silently falls back to the read tool, which tries to parse a JPEG as text. The config was right; the routing picked the wrong path.
- **Broken usage mapping makes every API call report zero tokens.** Every Gemini API call succeeds but usageMetadata never maps to OpenClaw's internal usage fields, so every call records 0 tokens. Billing, audit logs, and context tracking are structurally wrong, silently.
- **Session-scoped tool call ID counters collide in multi-user group chats.** A session-scoped tool call ID counter plus multi-user group chat produces collisions. Works in DMs, breaks in groups. Architecturally correct for the simple case, broken for the complex one.
- **Empty attachments pass with a valid token and HTTP 200.** Graph API permissions are valid, the token is valid, HTTP 200 returns, but downloadMSTeamsGraphMedia returns { media: [] }. The agent processes nothing and moves on.
- **Zero is suspicious; crashes are loud.** Verify bytes after media operations, log routing decisions, treat zero tokens or zero bytes as a warn rather than a pass, test the group chat path, and have the agent report that it can describe what it processed, not merely that it processed something.
