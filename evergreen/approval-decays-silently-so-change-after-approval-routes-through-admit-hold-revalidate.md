---
type: "evergreen"
title: "Approval decays silently, so change-after-approval routes through ADMIT, HOLD, REVALIDATE, and REFUSE"
created_at: "2026-12-19T04:09:59Z"
updated_at: "2026-12-19T04:09:59Z"
inputs: ["notes-on-github-kamanaka5502-elyria-ai-revalidation-engine-enterprise-ai-revalidation-reference", "acceptance-specifications-must-be-re-validated-when-any-material-part-of-the-system"]
provenance_urls: ["https://github.com/Kamanaka5502/elyria-ai-revalidation-engine", "https://arxiv.org/html/2611.22973v1", "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What revalidation triggers should an agentic system watch after a green run if the material change happens inside the model, the prompt, or the orchestration layer rather than the data?"]
---

# Approval decays silently, so change-after-approval routes through ADMIT, HOLD, REVALIDATE, and REFUSE

Agent synthesis

An approved AI system decays the moment a material change lands in the model, prompt, tool permissions, or environment, so the revalidation layer must turn every such change into an explicit decision instead of a silent green run.

According to [[notes-on-github-kamanaka5502-elyria-ai-revalidation-engine-enterprise-ai-revalidation-reference|the Elyria revalidation source]], AI approval is not permanent: the same system can be safe today and unsafe tomorrow if the model changes, the prompt changes, [[notes-on-github-kamanaka5502-elyria-ai-revalidation-engine-enterprise-ai-revalidation-reference|the data source]] changes, the retrieval corpus expands, agent tool permissions change, access policies shift, the deployment environment changes, or the business use case expands. The flow classifies the change event, checks approval freshness, runs evidence and owner review, and weighs the risk and boundary impact, then routes to four states: ADMIT when approval remains valid, HOLD when change evidence is incomplete, REVALIDATE when the change invalidates approval and renewed review is required, and REFUSE when continued use must stop because a critical control boundary changed, with an audit record preserved throughout.

The [[acceptance-specifications-must-be-re-validated-when-any-material-part-of-the-system|acceptance-specifications note]] makes the checker side of the boundary: the acceptance criteria and the validation triggers are versioned with the system and re-triggered on material change. [[notes-on-github-kamanaka5502-elyria-ai-revalidation-engine-enterprise-ai-revalidation-reference|The Elyria source]] adds the mechanism on the other side: a classified change with a freshness check and a routed decision, not a calendar.

That turns the trigger list from a taxonomy into an enforcement rule. The trigger list already covers model, prompt, data, tool, policy, access, source, and environment changes; the new piece is that each routed change has a named owner, a recorded audit record, and a fourth state for critical-boundary changes. Do not schedule revalidation on the calendar; wire the revalidation triggers to the material-change sources, and let the four-state decision decide what continues, stops, or gets renewed review.

## Where it comes from

- [[notes-on-github-kamanaka5502-elyria-ai-revalidation-engine-enterprise-ai-revalidation-reference|GitHub - Kamanaka5502/elyria-ai-revalidation-engine: Enterprise AI revalidation reference architecture for detecting when prior AI approval becomes stale after model, prompt, data, tool, policy, access, source, or environment change.]]

## What this builds on

- [[acceptance-specifications-must-be-re-validated-when-any-material-part-of-the-system|Acceptance specifications must be re-validated when any material part of the system changes]]
