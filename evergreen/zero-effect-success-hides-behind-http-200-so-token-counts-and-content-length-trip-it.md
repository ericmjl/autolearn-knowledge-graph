---
type: "evergreen"
title: "Zero-effect success hides behind HTTP 200, so token counts and content length trip it"
created_at: "2026-12-02T08:02:48Z"
updated_at: "2026-12-08T19:04:53Z"
inputs: ["notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts", "green-exit-codes-certify-nothing-so-verify-the-artifact", "notes-on-the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing"]
provenance_urls: ["https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co"]
refutation_status: "untested"
answers_questions: ["How do teams detect and alert on zero-effect success, where an agent reports done having changed nothing?", "How do you build artifact checks that do not share a failure mode with the agent's own work, and how do you operationalize a zero-effect success alarm?"]
links: [{"to": "green-exit-codes-certify-nothing-so-verify-the-artifact", "rel": "extends", "why": "Note A builds on Note B's artifact-verification rule by adding the token-count/content-length tripwire as a complementary layer."}]
---

# Zero-effect success hides behind HTTP 200, so token counts and content length trip it

Agent synthesis

Zero-effect success hides behind HTTP 200, so token counts and content length trip it. An agent run can report success while producing nothing usable: the call returns 200, tokens are spent, and the response is empty, whitespace, or an apology where a value belongs. The mechanism shows three shapes. The model refuses silently and answers 200 with no usable output. The model generates whitespace or filler, so tokens rise while meaning does not. A tool fails quietly and the model returns an explanation where downstream code expected a value, so the agent succeeded at speaking and failed at acting.

In [[notes-on-the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing|the blind-spot source]], Wu Long dates the same failure from the attempt side: harnesses verify that operations were attempted, not that they produced correct results. Four patterns fit one shape. A null imageModel silently reroutes image inputs to a read-tool parse of a JPEG instead of the vision fallback. Every Gemini call succeeds while usageMetadata never maps to the internal usage fields, so every call records 0 tokens and billing and audit logs are structurally wrong. A session-scoped tool-call ID counter collides in multi-user group chats while it works in DMs. An MS Teams Graph call returns HTTP 200 with a valid token and an empty media list, so the agent processes nothing and moves on. Crashes are loud; silent success has no feedback loop and compounds.

[[green-exit-codes-certify-nothing-so-verify-the-artifact|The green-exit-codes note]] closes the loop from the artifact side: because an agent generates its own control flow at runtime, the checks must read state the agent did not author. The blind-spot patterns and the token-count tripwire close it from the output side: log routing decisions, check bytes after media operations, treat zero tokens or zero bytes as a warn, test the multi-user path, and require the agent to say what it can describe about what it processed, not merely that it processed something. Run the cheap token check on every call, the artifact check before release, and refuse to conclude anything when the evidence is missing or stale. (see: [[green-exit-codes-certify-nothing-so-verify-the-artifact|green exit codes certify nothing, so verify the artifact]])

Start with the content check on every media and usage path, trip zero early, and reserve the release gate for artifacts the agent did not author.

## Where it comes from

- [[notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts]]
- [[notes-on-the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing|The Blind Spot Problem: When Your Agent Reports Success But Processes Nothing]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]

## How it relates

- Extends [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]: Note A builds on Note B's artifact-verification rule by adding the token-count/content-length tripwire as a complementary layer.
