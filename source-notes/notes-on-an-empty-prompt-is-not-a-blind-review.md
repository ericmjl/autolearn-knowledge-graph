---
type: "source-note"
title: "Notes on: An Empty Prompt Is Not a Blind Review"
raw: "an-empty-prompt-is-not-a-blind-review"
url: "https://hexisteme.github.io/notes/an-empty-prompt-is-not-a-blind-review.html"
created_at: "2026-12-07T06:02:01Z"
updated_at: "2026-12-07T06:02:01Z"
---

# Notes on: An Empty Prompt Is Not a Blind Review

- Source: [[an-empty-prompt-is-not-a-blind-review]]
- Link: <https://hexisteme.github.io/notes/an-empty-prompt-is-not-a-blind-review.html>

## What it says

An author running adversarial review stages inside an agent harness found that an empty prompt did not make a reviewer blind. After writing the batch verdict report to disk, the adversarial agent's own file-and-grep mission swept the directory tree, found the report, read the reasoning it contained, and reacted to it. The lesson is that blindness is a property of the reviewer's reachable surface, not of the prompt string. An adversarial leg counts as blind only when the conclusion artifact is absent from every path the reviewer's tools can reach, and the sequencing control is to write the conclusion after the review finishes, not before. The post also scopes the claim: one confirmed contamination event, not a measured rate, and the definition does not apply to pure API calls that receive nothing but a prompt.

## Claims drawn from this source

- **An empty prompt is not a blind review for a tooled agent.** The adversarial agent's mission was to search the repository. It found a report file containing the author's own reasoning, even though the prompt carried nothing.
- **Blindness is defined by the reviewer's reachable surface.** Every path readable through the tools, mounts, search scope, and network attached to that agent. The conclusion must be absent from all of it, not just from the prompt.
- **Write the conclusion after the review finishes.** Hiding a conclusion after the fact is a race you can lose. Writing it late is not a race; it is the sequencing that does the work.
- **One confirmed contamination event, no measured rate.** The reviewer read the report and still reached the same verdict, so this is an example of the leak existing, not of it flipping outcomes. The author refuses to turn one incident into a bigger claim than the evidence supports.
- **Pure API calls are exempt.** A pure API leg that receives nothing but a prompt string has no reachable surface beyond that string, so an empty prompt is sufficient for blindness there.
- **If the surface cannot be controlled, log the review as contaminated.** Confirm the conclusion artifact is not on disk, or move it outside the reviewer's reachable path until the review finishes. Check the tools can actually reach the conclusion. If you cannot control it, do not call the review blind.
