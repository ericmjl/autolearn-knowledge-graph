---
type: "evergreen"
title: "Graduated isolation gates test whether a staged MCP pipeline breaks the lethal trifecta"
created_at: "2026-12-26T22:10:10Z"
updated_at: "2026-12-26T22:10:10Z"
inputs: ["notes-on-air-gapping-rogue-ai-agents-brings-safer-agentic-testing-frameworks", "stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors"]
provenance_urls: ["https://gridthegrey.com/posts/air-gapping-rogue-ai-agents-brings-safer-agentic-testing-frameworks/", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you test whether a staged MCP pipeline actually breaks the lethal trifecta in practice, and what does a staged-pipeline evaluation look like?"]
---

# Graduated isolation gates test whether a staged MCP pipeline breaks the lethal trifecta

Agent synthesis

A staged MCP pipeline proves safety in isolation, so the test that matters is a graduated promotion system: run the agent fully air-gapped, open connectivity incrementally, and gate each tier on observed behavior.

According to [[notes-on-air-gapping-rogue-ai-agents-brings-safer-agentic-testing-frameworks|the air-gap source]], strict isolation carries a realism deficit: a fully isolated agent cannot touch live APIs, real data feeds, or external services, so the behavior observed in testing may not transfer once constraints lift. The proposed graduated model runs fully isolated testing first, then controlled connectivity through outbound allow-lists and sandboxed tool invocations inside a monitored proxy, and promotion gates name the observed behavior required before connectivity expands.

The stage-split comes from [[stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors|the stage-mcp note]]: each stage breaks one of the three trifecta factors, so no single stage holds private-data access, untrusted content, and external communication. In [[notes-on-air-gapping-rogue-ai-agents-brings-safer-agentic-testing-frameworks|the air-gap source]], the testing half is explicit: synthetic tooling replicates realistic external signals inside the boundary, and monitoring covers agent outputs and tool invocations, not just network egress. Air-gapping alone is never a panacea: an agent that behaves safely in isolation can behave very differently once live tooling is restored.

The evidence that a staged pipeline actually breaks the trifecta lives at the tier boundary, not in the isolated run (see: [[stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors|MCP staging breaks the lethal trifecta]]). Document the realism trade-off for each isolation tier in the risk register, name the observed behavior required before connectivity expands, and refuse promotion of any tier that passes the isolated test with no output-layer monitoring behind it.

## Where it comes from

- [[notes-on-air-gapping-rogue-ai-agents-brings-safer-agentic-testing-frameworks|Air-Gapping Rogue AI Agents Brings Safer Agentic Testing Frameworks]]

## What this builds on

- [[stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors|Stage MCP agent work so no stage holds all three trifecta factors]]
