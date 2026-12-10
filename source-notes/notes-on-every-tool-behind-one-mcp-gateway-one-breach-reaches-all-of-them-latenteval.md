---
type: "source-note"
title: "Notes on: Every tool behind one MCP gateway. One breach reaches all of them. | LatentEval"
raw: "every-tool-behind-one-mcp-gateway-one-breach-reaches-all-of-them-latenteval"
url: "https://latenteval.ai/guides/mcp-gateway"
created_at: "2026-12-10T01:08:22Z"
updated_at: "2026-12-10T01:08:22Z"
---

# Notes on: Every tool behind one MCP gateway. One breach reaches all of them. | LatentEval

- Source: [[every-tool-behind-one-mcp-gateway-one-breach-reaches-all-of-them-latenteval]]
- Link: <https://latenteval.ai/guides/mcp-gateway>

## What it says

The LatentEval guide argues that an MCP gateway fronts many servers as one endpoint and concentrates identity, credentials, policy, and availability into a single process. It sizes that trade: at 99% health a gateway takes every tool offline about 14 minutes a day while five independent 99% servers failing together take well under a second of a year, a leaked gateway exposes the union of all ten tools' credentials, and even a healthy but slowing gateway hands agents a well-formed-but-wrong view of what they can do. The guidance is not to skip the gateway but to make it more reliable than the sum of what it fronts: more than one instance behind health checks, per-server scoped credentials, least-privilege tool filtering, and its own trace watched as closely as any server it fronts.

## Claims drawn from this source

- **Aggregation relocates reliability.** Many small contained failures become one large uncontained one, and many small credential leaks become one total one; a compromise in the gateway inherits the union of every tool's permissions, and a stall takes every tool offline at once.
- **Gateway outages are uncontainable by construction.** At 99% health a gateway blacks out every tool about 14 minutes a day; five independent 99% servers fail together well under a second a year, and a gateway fault has no sibling to route around.
- **propagation radius equals the entire toolset.** Ten tools behind one gateway make its propagation radius the whole toolset: leak one server's token and you lose one tool; leak the gateway and you lose ten.
- **A proxy moves bytes; a gateway forms opinions.** A proxy forwards traffic without deciding who the caller is, which credential to attach, or whether the call is allowed; a gateway authenticates the caller, brokers credentials, applies policy, and merges every server's tools into one endpoint.
- **A direct connection contains failure but scatters credentials.** Direct wiring contains a failure to one tool and is credentialed one-to-one, while a gateway contains credentials to one vault and scatters a single failure across every tool; the shape of the wiring is where the credentials and the failures live.
- **Tool filtering, scoped secrets, isolation, and supply-chain checks are the reliability primitives.** Docker's gateway runs each server in an isolated container, mounts secrets only into the target container at runtime, verifies provenance with SBOM and supply-chain checks on pull and run, and filters tools so the client only sees the subset it wants; the --enable allowlist turns least privilege into a flag.
- **OWASP wants servers as independent security domains.** OWASP warns about the confused deputy, where an MCP server acts with its own broad privileges rather than the user's, and against broad-scope aggregation like full Gmail access; it recommends treating each server as an untrusted independent domain, scoping credentials per server, and never sharing tokens across servers.
- **A degraded gateway hands agents a well-formed-but-wrong view.** A gateway that stays up but slows down, or silently drops a server from its merged tool list, gives the agent an orphaned or missing tool it still plans around, which propagates the error instead of stopping it.
- **A gateway is worth it only if it is more reliable than the sum it fronts.** Run one for three or more servers needing shared auth, one audit trail, or one kill switch; run redundant instances behind health checks, per-server scoped credentials, least-privilege tool filtering, and watch its own trace as closely as any server it fronts, or keep direct connections.
