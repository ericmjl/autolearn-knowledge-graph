---
title: "runner"
---

A runner is the component that executes a job or eval through the real path; in the gateway it is short-lived and cleans up afterward.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-building-a-least-privilege-ai-agent-gateway-for-infrastructure-automation-with-mcp-opa|Notes on: Building a Least-Privilege AI Agent Gateway for Infrastructure Automation with MCP, OPA, and Ephemeral Runners]] — "Execution runs in ephemeral runners that always clean up"
- [[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]] — "the runner goes through the real path, not a mock"

## Relations

- measured by [[Entities/Metric/slos|SLOs]] — "the architecture sets SLOs: policy decision latency under 100 ms, runner start latency under 2 s dev / 5 s staging" ([[Source Notes/notes-on-building-a-least-privilege-ai-agent-gateway-for-infrastructure-automation-with-mcp-opa|Notes on: Building a Least-Privilege AI Agent Gateway for Infrastructure Automation with MCP, OPA, and Ephemeral Runners]])
- part of [[Entities/Method/evals|evals]] — "Every eval has four parts: dataset, runner, grader, baseline." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
