---
type: "evergreen"
title: "Zero-effect success hides behind HTTP 200, so token counts and content length trip it"
created_at: "2026-12-02T08:02:48Z"
updated_at: "2026-12-02T08:02:48Z"
inputs: ["notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts", "green-exit-codes-certify-nothing-so-verify-the-artifact"]
provenance_urls: ["https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How do teams detect and alert on zero-effect success, where an agent reports done having changed nothing?"]
links: [{"to": "green-exit-codes-certify-nothing-so-verify-the-artifact", "rel": "extends", "why": "Note A builds on Note B's artifact-verification rule by adding the token-count/content-length tripwire as a complementary layer."}]
created: "2026-12-02T08:02:48Z"
date: "2026-12-02"
---
Agent synthesis

Zero-effect success hides behind HTTP 200, so token counts and content length are the first tripwires. An agent run can report success while producing nothing usable: the call returns 200, tokens are spent, and the response is empty, a whitespace line, or an apology where a value belongs. The mechanism shows three shapes. The model refuses silently and answers 200 with no usable output. The model generates whitespace or filler, so tokens rise while meaning does not. A tool fails quietly and the model returns an explanation where downstream code expected a value, so the agent succeeded at speaking and failed at acting.

The green-exit-codes note closes the loop from the artifact side: because an agent generates its own control flow at runtime, checks must assert on state the agent did not author, and a passing artifact check is the only evidence that actually certifies work happened. The token-count detector closes it from the other end, flagging the three failure shapes before the result ever propagates. The two are complementary layers, not substitutes: the token check answers whether the model produced anything at all on every call, the artifact check answers whether the work the model claims exists actually exists at release, and a release gate that trusts neither is just another silent failure in waiting.

The synthesis is concrete. Log output token count as a metric on every response, flag runs where tokens are spent but the stripped response is empty or suspiciously small, and page on zero-effect success rather than only on crashes. Then keep the artifact checks, because a non-empty response is not proof the work happened. Run the cheap token check on every call, the artifact check before release, and refuse to conclude anything when the evidence is missing or stale. (see: green exit codes certify nothing, so verify the artifact)

## Where it comes from

- [[notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]

## How it relates

- Extends [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]: Note A builds on Note B's artifact-verification rule by adding the token-count/content-length tripwire as a complementary layer.

## Entities mentioned

- [[Entities/Concept/zero-effect-success|Zero-effect success]] (Concept)
- [[Entities/Method/artifact-check|artifact check]] (Method)
- [[Entities/Method/token-check|token check]] (Method)
- [[Entities/Metric/output-token-count|Output token count]] (Metric)
