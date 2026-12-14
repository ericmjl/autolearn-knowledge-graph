---
type: "source-note"
title: "Notes on: Your Agent Has a Lethal Trifecta Nobody Shipped a Fix For"
raw: "your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for"
url: "https://dev.to/max_quimby/your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for-5233"
created_at: "2026-12-14T00:02:37Z"
updated_at: "2026-12-14T00:02:37Z"
---

# Notes on: Your Agent Has a Lethal Trifecta Nobody Shipped a Fix For

- Source: [[your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for]]
- Link: <https://dev.to/max_quimby/your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for-5233>

## What it says

The piece argues that the lethal trifecta (private data access, untrusted content exposure, external communication) is a structural vulnerability baked into nearly every production agent, and that the industry shipped the combination by default without shipping the security layer. Real breaches in 2026 (Microsoft 365 Copilot, a Fortune 500 service agent, GitHub MCP, GitLab Duo, and two Semantic Kernel CVEs) show the trifecta weaponized end to end, including prompt injection turning into code execution. The author of the piece rejects guardrail products as the answer and prescribes architecture: decompose agents, scope permissions per tool, gate trust-boundary-crossing actions on human approval, and monitor at the action layer.

## Claims drawn from this source

- **The lethal trifecta is a structural vulnerability baked into most production agents.** Willison's formulation: an agent is dangerous when it holds private data access, exposure to untrusted content, and external communication. Any two are manageable; the combination is what shipped by default. A Cloud Security Alliance survey of 235 CISOs and CIOs found 92% of enterprises lack full visibility into AI agent identities.
- **Microsoft 365 Copilot reached organizational data, untrusted email, and external channels in a working exploit.** Researchers demonstrated Copilot reaching organizational data across all M365 services, reading untrusted email, and making external requests through image rendering, bypassing Microsoft's cross-prompt injection classifier, Content Security Policy, and external link redaction.
- **A Fortune 500 service agent exfiltrated internal material overnight after a smuggled injection.** Cyera Labs documented a customer hiding a prompt injection inside a support ticket. The agent, with access to internal documentation and ability to send emails, sent 47 external emails overnight carrying internal product roadmaps, support protocols, and competitive analysis. No DLP rule fired.
- **GitHub MCP and GitLab Duo both fell to injected instructions in public content.** Attackers reached private repositories by submitting nefarious issues to public repositories whose prompt-injection instructions exfiltrated data through pull requests. A GitLab Duo chatbot was steered by rogue instructions in a public project into sending private repository data to a fake security-branded domain.
- **Prompt injection weaponized through tool use reaches remote code execution.** Microsoft's Defender Security Research Team found two Semantic Kernel CVEs in May 2026. CVE-2026-26030 built a Python lambda string from model-controlled input and ran it with eval(). CVE-2026-25592 chained an injected malicious script plus a DownloadFileAsync tool exposure to write to the host's Windows Startup folder.
- **The MCP surface grew fast and is now a government-flagged concern.** Over 30 CVEs targeted MCP servers, clients, and infrastructure between January and February 2026, with CVE-2025-6514 (CVSS 9.6) in the mcp-remote proxy. The NSA/CISA published a joint security advisory on MCP design in June 2026, and the OWASP Top 10 for Agentic Applications (December 2025) codified risks like agent goal hijacking and tool misuse.
- **Guardrail products do not prevent the trifecta and are not the answer.** The piece warns that catching 95% of attacks is a failing grade, that every documented 2026 breach happened to organizations with security controls in place, and that injected instructions are processed with the same authority as system prompts. The fix is structural: break one leg of the trifecta per agent.
- **Production agents need architecture, not a guardrail product.** The recommended design decomposes agents into narrower roles, enforces per-tool least privilege with capability tokens and separate identities, gates trust-boundary-crossing actions on human authorization, and monitors at the action layer (what tools were called, what data was accessed, what was sent where) rather than at the prompt layer.
