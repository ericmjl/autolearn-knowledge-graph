---
type: "evergreen"
title: "Layered artifact checks, not the loop's green exit, verify an agent run"
created_at: "2026-12-25T04:11:12Z"
updated_at: "2026-12-25T04:11:12Z"
inputs: ["notes-on-verify-what-agents-produce", "green-exit-codes-certify-nothing-so-verify-the-artifact"]
provenance_urls: ["https://about.gitlab.com/ai-native-playbook/topics/governing-and-scaling/verify-what-agents-produce/", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What concrete artifact-level checks distinguish an agent run that reported success having touched nothing from one that did real work?"]
---

# Layered artifact checks, not the loop's green exit, verify an agent run

Agent synthesis

A green exit code is a self-assessment, so verification has to move into a layered set of checks that read the work product, not the loop's own claim. In [[notes-on-verify-what-agents-produce|the GitLab verification playbook]], objective checks such as formatting, types, dependency policy, and security and correctness rules run as close to authoring as possible, smaller changes keep each review layer faster and safer, and acceptance criteria are defined before implementation so the question shifts from "does this code look reasonable?" to "does it satisfy the behavior we defined?"

The checks split into three layers. Deterministic checks handle the rules, agent reasoning handles the reasoning, and selective human judgment stays for the close calls, with review depth tiered by change risk from a light pass to full scrutiny. Independence is the key property any review layer must have: a reviewer that shares the author's assumptions finds the same things plausible and misses the same edge cases, while a separate model or a separate session produces an evaluation the way an unfamiliar senior engineer would. A fixed number of review iterations stops the loop of rerunning a review that finds new findings each time; one merge request run through an agent ten times produced ten different sets of findings, so the team passes early findings forward and caps reruns. This is where layered review meets the ceiling on iterations (see: [[green-exit-codes-certify-nothing-so-verify-the-artifact|green exit codes certify nothing, so verify the artifact]]).

The test target is the artifact, not the trace. According to [[green-exit-codes-certify-nothing-so-verify-the-artifact|the green-exit note]], checks must assert on state the agent did not author, such as a row existing, a file on disk, a branch pushed, and must not share a failure mode with the work. That is the concrete distinction between an agent reporting success having touched nothing and one that did real work: the first leaves no artifact; the second leaves one.

Ship one deterministic gate near authoring, cap the review iterations, and require the independent pass before anyone relies on the result.

## Where it comes from

- [[notes-on-verify-what-agents-produce|Verify what agents produce]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]
