---
type: "evergreen"
title: "Taint and a capability gate are the handoff control for untrusted stages"
created_at: "2026-12-05T19:04:25Z"
updated_at: "2026-12-05T19:04:25Z"
inputs: ["notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs", "stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors"]
provenance_urls: ["https://antigravitylab.net/en/articles/agents/antigravity-untrusted-input-taint-tracking-capability-downgrade", "https://martinfowler.com/articles/agentic-ai-security.html", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What re-verification do staged MCP pipelines need at the handoff between stages so that a stage that reads untrusted content cannot silently launder its output into the credential-holding stage?"]
created: "2026-12-05T19:04:25Z"
date: "2026-12-05"
---
Agent synthesis

Taint and a capability gate are the re-verification that a staged MCP pipeline needs at the handoff between a stage that reads untrusted content and the stage that holds credentials. The staged-MCP evergreen separates the work so no single stage holds all three trifecta factors, but separation alone does not stop a tainted stage from handing a clean-looking summary to the credential-holding stage. The new source shows the missing re-verification: a monotonic per-run taint flag, set the moment untrusted text enters the context, plus a capability gate that makes side-effecting tools unrunnable in a tainted run. (see: stage MCP work so no stage holds all three trifecta factors)

The mechanism is propagation. A stage that ingests external text raises the flag and never clears it within the run, because a decision built on a tainted summary inherits the taint. Every path that puts external text into the context must funnel through one ingest entry point, otherwise the taint record gets dropped somewhere and the gate cannot see it. Side-effecting tools like push, file write, and network send become unrunnable while read-only tools stay allowed, so the tainted stage keeps doing most of its work and only the last dangerous step is stopped.

The remaining design is mechanical, not aspirational. Classify tools by whether effects leak outward and tip anything ambiguous to the safe side. Wrap ingested text in delimiters declaring it is data and pre-replace delimiter characters in the payload so an attacker cannot close the fence early. Treat detection heuristics as a loud alarm, never as the stop, since pattern-matching suspicious commands is trivially evaded. In the author's 30-day run, all roughly 620 runs that ingested external input raised taint, the gate blocked four side-effect calls that were design-looseness leaks rather than attacks, detection fired twice and both firings were false positives, and zero legitimate updates were stopped.

The synthesis with the staged evergreen is that staging and taint are two layers of one control. Staging shrinks the surface each stage must hold; the taint flag and the capability gate re-verify the boundary between stages so a stage that reads untrusted content cannot quietly launder its output into the credential stage. The failure mode should be demotion to human review rather than a crash, and the rule across runs is that the stage that reads untrusted content carries no credentials, and any handoff across that boundary re-checks the flag. Stage the work first, then wire a single ingest entry point, a monotonic taint flag, and a side-effect gate, and treat a trip of the gate as a demotion to human review rather than an error.

## Where it comes from

- [[notes-on-before-a-stray-instruction-in-a-fetched-page-drives-your-unattended-agent-tainting-inputs|Before a Stray Instruction in a Fetched Page Drives Your Unattended Agent — Tainting Inputs to Downgrade Capabilities]]

## What this builds on

- [[stage-mcp-agent-work-so-no-stage-holds-all-three-trifecta-factors|Stage MCP agent work so no stage holds all three trifecta factors]]

## Entities mentioned

- [[Entities/Concept/demotion-to-human-review|Demotion to human review]] (Concept)
- [[Entities/Concept/read-only-tools|Read-only tools]] (Concept)
- [[Entities/Concept/side-effecting-tools|Side-effecting tools]] (Concept)
- [[Entities/Concept/taint-flag|Taint flag]] (Concept)
- [[Entities/Concept/trifecta-factors|Trifecta factors]] (Concept)
- [[Entities/Method/capability-gate|capability gate]] (Method)
- [[Entities/Method/detection-heuristics|detection heuristics]] (Method)
- [[Entities/Method/ingest-entry-point|Ingest entry point]] (Method)
- [[Entities/Method/staged-mcp-pipeline|Staged MCP pipeline]] (Method)
