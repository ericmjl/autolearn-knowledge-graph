---
type: "source-note"
title: "Notes on: LLM Evals Course Lesson 7: Interfaces for Human Review"
raw: "llm-evals-course-lesson-7-interfaces-for-human-review"
url: "https://thingsithinkithink.blog/posts/2025/01-23-llm-evals-lesson-7-interfaces-for-human-review/"
created_at: "2026-12-16T06:03:10Z"
updated_at: "2026-12-16T06:03:10Z"
---

# Notes on: LLM Evals Course Lesson 7: Interfaces for Human Review

- Source: [[llm-evals-course-lesson-7-interfaces-for-human-review]]
- Link: <https://thingsithinkithink.blog/posts/2025/01-23-llm-evals-lesson-7-interfaces-for-human-review/>

## What it says

Notes from lesson 7 of Hamel Husain and Shreya Shankar's LLM evaluation course on interfaces for human review of LLM outputs, covering custom interfaces over spreadsheets, usability heuristics, and strategic sampling of traces for human review. The core argument is that review is a bottleneck, that custom interfaces multiply review throughput, and that a blended sampling policy with about 100 traces per week directs limited reviewer bandwidth toward uncertainty and failure cases instead of the full log stream.

## Claims drawn from this source

- **Custom interfaces give roughly 10x review throughput over spreadsheets.** Shreya mentioned reviewing 200 traces per hour with good interfaces; the author's team reviewed about 20 traces per hour in spreadsheets, and one person can build the interfaces in about half an hour.
- **Human review bandwidth is limited to about 100 traces per week.** Reviewers cannot examine every trace; the lecture aims for about 100 traces per week rather than the full log stream.
- **Strategic sampling blends random, uncertainty, and failure-driven queues.** The blend is roughly 20% random for an unbiased health check, 50% uncertainty (traces where automated judges disagree or have low confidence), and 30% failure-driven (guardrail violations, exceptions, user-flagged bugs); a fresh batch is regenerated daily.
- **Uncertainty sampling surfaces edge cases automatically.** Selecting traces where automated judges disagree or have low confidence surfaces the edge cases without the reviewer having to hunt for them.
- **Progress bars change review completion.** In early user studies without progress bars, people reviewed 3-4 traces then stopped; with a progress bar they pushed through to completion.
- **Batch-labeling similar traces comes after pattern understanding.** After multiple rounds of error analysis, traces are clustered and labels applied in batch; this is only done after understanding the patterns, and people find specification issues within about five open codes.
- **Context ribbons carry pipeline version, user segment, and previous judge verdicts.** The ribbon shows pipeline version, user segment, and previous automated judge verdicts so reviewers can decide without hunting for information.
- **LLM-as-judge assistance is judicious and human-verified.** An LLM can flag potential instances in long documents to save hunting, but the human still verifies, and it should not appear in the first interface version.
