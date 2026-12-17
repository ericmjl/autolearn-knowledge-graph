---
type: "source-note"
title: "Notes on: GitHub - anilloutombam/mcp-failure-lab: Test how MCP clients handle failures and recover. Run repeatable scenarios against built-in faults or external MCP servers."
raw: "github-anilloutombam-mcp-failure-lab-test-how-mcp-clients-handle-failures-and-recover-run"
url: "https://github.com/anilloutombam/mcp-failure-lab"
created_at: "2026-12-17T13:04:03Z"
updated_at: "2026-12-17T13:04:03Z"
---

# Notes on: GitHub - anilloutombam/mcp-failure-lab: Test how MCP clients handle failures and recover. Run repeatable scenarios against built-in faults or external MCP servers.

- Source: [[github-anilloutombam-mcp-failure-lab-test-how-mcp-clients-handle-failures-and-recover-run]]
- Link: <https://github.com/anilloutombam/mcp-failure-lab>

## What it says

MCP Failure Lab is a repeatable test tool for how MCP clients behave when servers misbehave: timeouts, cancellation races, transport loss, and invalid responses. It launches built-in fault tools (oversized, truncated, and malformed responses, bad progress notifications, session loss) over stdio and local Streamable HTTP, and checks both the failed call and what happens next. The repository documents real SDK divergences: Python 2.2.0 left a connection closed after an interrupted HTTP response, Rust 3.4.0 and Ruby 1.6.1 accepted malformed responses, and Java 2.0.1 left the next ping timing out after a stdio violation. The project reports per-SDK results with pinned versions and limitations.

## Claims drawn from this source

- **MCP clients diverge on the same fault.** A timeout may leave a connection usable; an interrupted response may close it; a malformed reply may be rejected by one client and accepted by another.
- **A detected fault does not prove recovery.** Trigger a fault, record its outcome, then make a second request on the same connection; the follow-up must succeed too.
- **stdio disconnects need a fresh process.** A stdio disconnect terminates the server process and requires a new process and connection, while the HTTP listener and other requests remain available.
- **Oversized responses have a hard cap.** oversized_response accepts sizeBytes from 0 through 262,144; the built-in 64 KiB scenario checks exact returned size and a follow-up request, and an integration test confirms a stdio client with a 4 KiB limit accepts 1 KiB and rejects 8 KiB.
- **Truncated responses close stdio but not HTTP.** truncated_response cuts the response at the named after-result-key point: on stdio it writes an incomplete JSON-RPC response and closes the connection; on HTTP it ends the JSON body or SSE data field before the value, leaving the listener and other requests available.
- **Duplicate responses surface only in TypeScript.** All five tested SDKs completed the next ping after a duplicate-response scenario; TypeScript reported the duplicate through its error callback while the other harnesses surfaced no call-level duplicate error.
- **SDK results differ by version and transport.** Story tracks: Python 2.2.0 stayed closed after an interrupted HTTP response and raised an ExceptionGroup (#3522); Rust 3.4.0 accepted a response with both result and error (#1283); Ruby 1.6.1 accepted responses missing jsonrpc or declaring jsonrpc 1.0 in all three repeats (#589); Java 2.0.1 accepted jsonrpc 1.0 and left the next ping timing out over stdio after invalid messages (#1156, #1157).
- **Failures are CI-repeatable but not universal.** Save scenario files with expectations and timeouts and produce a JUnit report (exit 0 passed, 1 load/execute failure, 2 assertion failure); pin the Failure Lab package version so upgrades do not change the test environment. Results vary by SDK, version, transport, and protocol, so a passing run is evidence for that combination, not a guarantee.
