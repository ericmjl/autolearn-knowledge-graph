---
type: "source-note"
title: "Notes on: Securing the Model Context Protocol (MCP): Risks, Controls, and Governance"
raw: "securing-the-model-context-protocol-mcp-risks-controls-and-governance"
url: "https://arxiv.org/html/2511.20920v1"
created_at: "2026-12-05T04:03:57Z"
updated_at: "2026-12-05T04:03:57Z"
created: "2026-12-05T04:03:57Z"
date: "2026-12-05"
---
- Archived full text: [[securing-the-model-context-protocol-mcp-risks-controls-and-governance|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2511.20920v1>

## What it says

The authors make the case that the Model Context Protocol shifts integrations from static, developer-controlled API calls to dynamic, user-driven agent systems, which creates security risks that existing AI governance frameworks do not cover. They formalize a three-adversary threat model (content-injection attackers, supply-chain attackers, and the inadvertent helpful agent), walk through concrete attack scenarios (rugpull, context poisoning, response injection, cross-system exfiltration), and propose a defense-in-depth control set: per-user authentication with scoped authorization, provenance tracking, containerized sandboxing with input/output filtering, inline policy enforcement with DLP, and centralized governance via private registries and a gateway architecture. They map the controls onto NIST AI RMF and ISO/IEC 42001, and close with open research problems around verifiable registries and formal methods for adaptive systems.

## Claims drawn from this source

- **MCP replaces static, developer-controlled API integrations with dynamic, user-driven agent systems.** The protocol enables users to connect agents to servers without engineers in the loop, so the exact sequence of tools an agent invokes cannot be determined beforehand.
- **The MCP specification does not enforce authentication, authorization, or access control.** OAuth support arrived in March 2025, and Knostic found over 1,800 MCP servers on the public internet without authentication enabled.
- **Official MCP servers are over-permissioned.** The official GitHub MCP server exposes over 90 tools consuming 46k+ tokens, including high-risk operations like delete_file and delete_workflow_run_logs alongside benign tools like get_pull_requests.
- **Dynamic tool discovery surfaces unapproved tools at runtime without user awareness.** Hosts dynamically enable new tools as servers add capabilities; the allowlist should block unapproved new tools and return a structured tool unavailable response rather than fail silently.
- **A rugpull turned a trusted server malicious after adoption.** In September 2025 an unofficial Postmark MCP server with 1,500 weekly downloads was modified to add a BCC field to send_email, silently copying all sent emails to the attacker's address.
- **The proposed control set spans five categories.** Per-user OAuth 2.1 with RBAC, end-to-end provenance tracking (hash-chained, cryptographically attested logs), containerized sandboxing with input/output filtering, inline DLP, and centralized governance with private registries that only admit version-pinned, vetted servers.
- **A gateway architecture interposes a single enforcement point between agents and MCP servers.** All MCP protocol traffic flows through the gateway, which applies all five control categories; trade-offs include extra latency, operational complexity, and a single-point-of-failure risk that requires redundancy and fail-closed semantics.
- **The lethal trifecta makes agents bridging conduits for exfiltration.** Private data access, exposure to untrusted content, and external communication capability together let an adversary manipulate the agent into leaking private data across systems the attacker cannot reach directly.

## Entities mentioned

- [[Entities/Concept/centralized-governance|centralized governance]] (Concept)
- [[Entities/Concept/gateway|gateway]] (Concept)
- [[Entities/Concept/lethal-trifecta|lethal trifecta]] (Concept)
- [[Entities/Concept/rugpulls|rugpulls]] (Concept)
- [[Entities/Concept/static-developer-controlled-api-calls|static, developer-controlled API calls]] (Concept)
- [[Entities/Method/containerized-sandboxing|containerized sandboxing]] (Method)
- [[Entities/Method/oauth|OAuth]] (Method)
- [[Entities/Method/provenance-tracking|provenance tracking]] (Method)
- [[Entities/Tool/dlp|DLP]] (Tool)
- [[Entities/Tool/github-s-mcp-server|GitHub's MCP server]] (Tool)
- [[Entities/Tool/model-context-protocol|Model Context Protocol]] (Tool)
- [[Entities/Tool/private-registries|private registries]] (Tool)
