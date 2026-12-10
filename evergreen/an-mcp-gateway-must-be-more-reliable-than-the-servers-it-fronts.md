---
type: "evergreen"
title: "An MCP gateway must be more reliable than the servers it fronts"
created_at: "2026-12-10T01:17:09Z"
updated_at: "2026-12-10T01:17:09Z"
inputs: ["notes-on-every-tool-behind-one-mcp-gateway-one-breach-reaches-all-of-them-latenteval", "an-mcp-gateway-turns-tool-policy-into-a-class-level-invariant"]
provenance_urls: ["https://latenteval.ai/guides/mcp-gateway", "https://arxiv.org/html/2511.20920v1", "https://developers.openai.com/api/docs/guides/reasoning", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["What do teams do about fail-open vs fail-closed policy when a single MCP gateway enforcement point could itself become the weak link?"]
---

# An MCP gateway must be more reliable than the servers it fronts

Agent synthesis

An MCP gateway concentrates both permission and availability into one process, so it must be made more reliable than the sum of the servers it fronts. The round numbers come from [[notes-on-every-tool-behind-one-mcp-gateway-one-breach-reaches-all-of-them-latenteval|the LatentEval guide]]: at 99% health a gateway blacks out every tool about 14 minutes a day, while five independent 99% servers fail together well under a second a year, and ten tools behind one gateway make its propagation radius the entire toolset.

[[an-mcp-gateway-turns-tool-policy-into-a-class-level-invariant|The sampled MCP-gateway note]] makes the enforcement case: per-call checks cannot see the failure class that crosses calls and servers, so tool policy wants one enforcement point. The reliability half of that same class comes from [[notes-on-every-tool-behind-one-mcp-gateway-one-breach-reaches-all-of-them-latenteval|the LatentEval guide]]: the gateway is both the single credential vault and the single point of failure at once, and the OWASP MCP guidance warns that this is exactly where token sharing becomes the path of least resistance, the confused-deputy pattern, where a server acts with its own broad privileges instead of the requesting user's permissions, and broad-scope aggregation, where a read-only need becomes full mail access.

The quieter failure is degradation. A gateway that stays up but slows down, or silently drops a server from its merged tool list, hands the agent a well-formed-but-wrong view of what it can do; an orphaned tool that the agent still plans around propagates the error instead of stopping it. The enforcement logic was right while the machinery around it moved, which is why the class lives in the machinery and not in any single gate.

Run the gateway the way its concentration demands: more than one instance behind health checks, so a single fault has a sibling to route around; per-server scoped credentials, so a compromise is not automatically total; least-privilege tool filtering, the Docker --enable allowlist that turns the grant into a flag; container isolation with secrets mounted only into the target container; supply-chain verification on pull and run; and its own trace watched at least as closely as any server it fronts. Run one only when three or more servers genuinely need shared authentication, one audit trail, or one kill switch; otherwise keep direct connections, which contain a failure to one tool at the cost of scattered credentials. The design that centralizes risk has to be the most reliable thing you operate, because everything downstream inherits its bad minutes.

## Where it comes from

- [[notes-on-every-tool-behind-one-mcp-gateway-one-breach-reaches-all-of-them-latenteval|Every tool behind one MCP gateway. One breach reaches all of them. | LatentEval]]

## What this builds on

- [[an-mcp-gateway-turns-tool-policy-into-a-class-level-invariant|An MCP gateway turns tool policy into a class-level invariant]]
