---
type: "evergreen"
title: "Failure-injection replay, not health checks, proves an MCP gateway survives faults"
created_at: "2026-12-17T13:12:50Z"
updated_at: "2026-12-17T13:12:50Z"
inputs: ["notes-on-github-anilloutombam-mcp-failure-lab-test-how-mcp-clients-handle-failures-and-recover-run", "an-mcp-gateway-must-be-more-reliable-than-the-servers-it-fronts"]
provenance_urls: ["https://github.com/anilloutombam/mcp-failure-lab", "https://latenteval.ai/guides/mcp-gateway", "https://arxiv.org/html/2511.20920v1", "https://developers.openai.com/api/docs/guides/reasoning", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["What does the MCP gateway need beyond health checks to survive silent degradation and dropped servers?"]
---

# Failure-injection replay, not health checks, proves an MCP gateway survives faults

Agent synthesis

An MCP gateway proves its resilience by being replayed at the fault boundary, not by passing a health check. According to [[notes-on-github-anilloutombam-mcp-failure-lab-test-how-mcp-clients-handle-failures-and-recover-run|the MCP failure-injection source]], trigger a fault, record the outcome, then issue a second request on the same connection, because a detected fault without a successful follow-up proves nothing. That is the class-level move the reliability framing in [[an-mcp-gateway-must-be-more-reliable-than-the-servers-it-fronts|the gateway reliability evergreen]] calls for: the gateway concentrates availability and permission into one process, and health endpoints cannot tell a live process apart from a zombie.

Health checks answer one question: is the gateway up? They do not answer whether a dropped server, an interrupted response, or a malformed reply leaves the next call survivable. The evidence splits on exactly that axis. Python SDK 2.2.0 stayed closed after an interrupted HTTP response, rejected the next request, and raised an ExceptionGroup during cleanup; a stdio disconnect terminates the server and needs a fresh process, while an HTTP listener survives its own truncated response; oversized_response takes a sizeBytes from 0 through 262,144, and the integration test confirms a stdio client with a 4 KiB limit accepts 1 KiB and rejects 8 KiB. In the duplicate-response comparison all five tested SDKs completed the next ping, but only TypeScript surfaced the duplicate through its error callback, leaving the other four harnesses silent.

Java 2.0.1 accepted jsonrpc: "1.0" over both transports, and over stdio the next ping timed out after a response carrying both result and error; Ruby 1.6.1 accepted a missing jsonrpc over stdio and HTTP in all three repeats; Rust 3.4.0 accepted the both-result-and-error shape over stdio and HTTP. The symptom-to-SDK map differs by version, transport, and protocol, so a green health endpoint is not evidence that any client survives the fault.

Add repeatable failure scenarios to the gateway's CI: pick a fault tool, set expectations and timeouts, record the outcome, then ping the same connection afterward. Pin the failure-injection package version, run stdio and HTTP separately, and treat any unproven follow-up as a failed health check. In [[an-mcp-gateway-must-be-more-reliable-than-the-servers-it-fronts|the reliability evergreen]], the gateway must be the most reliable thing you operate; the failure-injection harness turns that bar from an uptime number into a repeatable test (see: [[an-mcp-gateway-must-be-more-reliable-than-the-servers-it-fronts|the gateway must be more reliable than the servers it fronts]]).

## Where it comes from

- [[notes-on-github-anilloutombam-mcp-failure-lab-test-how-mcp-clients-handle-failures-and-recover-run|GitHub - anilloutombam/mcp-failure-lab: Test how MCP clients handle failures and recover. Run repeatable scenarios against built-in faults or external MCP servers.]]

## What this builds on

- [[an-mcp-gateway-must-be-more-reliable-than-the-servers-it-fronts|An MCP gateway must be more reliable than the servers it fronts]]
