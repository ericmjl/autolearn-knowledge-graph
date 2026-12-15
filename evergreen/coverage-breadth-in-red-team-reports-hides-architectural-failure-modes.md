---
type: "evergreen"
title: "Coverage breadth in red-team reports hides architectural failure modes"
created_at: "2026-12-15T17:07:36Z"
updated_at: "2026-12-15T17:07:36Z"
inputs: ["notes-on-the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think", "a-failure-mode-taxonomy-is-a-living-threat-modeling-tool-not-a-static-checklist", "notes-on-updating-the-taxonomy-of-failure-modes-in-agentic-ai-systems-what-a-year-of-red-teaming"]
provenance_urls: ["https://luminitydigital.com/coverage-illusion-red-team-metrics-architectural-failure-modes/", "https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/", "https://www.splunk.com/en_us/blog/artificial-intelligence/rag-failure-modes.html", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What operational evidence should trigger a refresh of an agentic AI failure-mode taxonomy, and how often should red-team evidence be folded back in?"]
---

# Coverage breadth in red-team reports hides architectural failure modes

Agent synthesis

Red-team coverage reports measure breadth across an enumerable surface taxonomy, and that breadth is not depth against the architectural failure modes that break production agents. According to [[notes-on-the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think|the coverage-illusion source]], vendor coverage reports are scoped against OWASP LLM Top 10, MITRE ATLAS, and benchmark suites like AgentDojo, which name input modalities and attack techniques rather than where trust boundaries break. A system can pass a full surface-coverage pass and still be exploitable through a cross-agent composition path that the surface taxonomy does not list as a checkable category.

The mechanism splits the two taxonomies. [[a-failure-mode-taxonomy-is-a-living-threat-modeling-tool-not-a-static-checklist|The sampled taxonomy note]] argues that a taxonomy survives drift only when refreshed against live operational evidence, and it folds red-team evidence back in when a new capability class or incident appears. [[notes-on-the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think|The coverage-illusion source]] adds the missing axis: the taxonomy needs to organize failure modes around where the system's assumptions break (composition seams, authorization layer placement, trust boundary inversion under retrieval, goal-trajectory drift), not around what is enumerable from outside. A year of red teaming against deployed systems can confirm, falsify, and surface surface-taxonomy modes, but it cannot find a composition failure that no surface taxonomy lists.

The three pressures that keep the gap open make the refresh cadence structural, not a choice: red-team economics price scoped engagements against enumerable test plans, vendor incentives reward breadth numbers, and procurement compares the same single percentages. [[notes-on-updating-the-taxonomy-of-failure-modes-in-agentic-ai-systems-what-a-year-of-red-teaming|The Microsoft red-team source]] shows the living-taxonomy answer: v1.0 fell short of a year of real-world red-teaming, and v2.0 added seven modes and their mitigations. [[notes-on-the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think|The coverage-illusion source]] says that refresh does not close the gap by itself, because the report still anchors on the surface taxonomy. A coverage report anchored to architectural failure modes, naming which deployment-specific assumptions were probed, and disclosing uncertainty where coverage is incomplete, is the artifact that would not give false confidence.

Treat the coverage number as a surface-breadth report, not a security signal. Refresh the taxonomy on every new capability class, incident, or deployment pattern, and separately report which architectural assumptions were probed and which remain untestable. A refresh that only grows the surface taxonomy re-derives yesterday's number.

## Where it comes from

- [[notes-on-the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think|The Coverage Illusion: Why Red-Team Metrics Don't Measure What You Think]]
- [[notes-on-updating-the-taxonomy-of-failure-modes-in-agentic-ai-systems-what-a-year-of-red-teaming|Updating the taxonomy of failure modes in agentic AI systems: What a year of red teaming taught us | Microsoft Security Blog]]

## What this builds on

- [[a-failure-mode-taxonomy-is-a-living-threat-modeling-tool-not-a-static-checklist|A failure-mode taxonomy is a living threat-modeling tool, not a static checklist]]
