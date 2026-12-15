---
type: "source-note"
title: "Notes on: The Coverage Illusion: Why Red-Team Metrics Don't Measure What You Think"
raw: "the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think"
url: "https://luminitydigital.com/coverage-illusion-red-team-metrics-architectural-failure-modes/"
created_at: "2026-12-15T17:02:44Z"
updated_at: "2026-12-15T17:02:44Z"
---

# Notes on: The Coverage Illusion: Why Red-Team Metrics Don't Measure What You Think

- Source: [[the-coverage-illusion-why-red-team-metrics-don-t-measure-what-you-think]]
- Link: <https://luminitydigital.com/coverage-illusion-red-team-metrics-architectural-failure-modes/>

## What it says

Luminity Digital (Tom M Gomez, 2026-05-11) argues that agentic AI red-team coverage reports measure breadth across a surface taxonomy of enumerable attack categories, not depth against an architectural failure-mode taxonomy. A system can pass a comprehensive prompt-injection red team and remain exploitable through a composition failure the surface taxonomy does not include. Credible coverage reporting would anchor to an architectural taxonomy, name the deployment-specific assumptions probed, and disclose uncertainty where coverage is incomplete. The gap persists because of red-team economics, vendor incentives for breadth, and procurement comparability.

## Claims drawn from this source

- **Coverage metrics measure breadth, not depth against architectural failure modes.** Surface taxonomies (OWASP LLM Top 10, OWASP Agentic Security Initiative, MITRE ATLAS, AgentDojo) organize around enumerable categories a red team can list and scope; a full surface-coverage pass does not rule out architectural failure modes such as composition failures, trust boundary inversions, and authorization layer placement.
- **Cross-agent execution is a composition failure invisible to surface coverage.** Triedman et al. (2025), Multi-Agent Systems Execute Arbitrary Malicious Code, shows multi-agent systems can be induced to execute arbitrary malicious code through cross-agent execution paths, a class the surface taxonomy does not list as a checkable category.
- **Three structural pressures hold the coverage gap open.** Red-team economics (scoped, time-boxed engagements priced against enumerable test plans), vendor incentives (coverage breadth beats depth in comparison sheets), and customer expectations (comparable percentages travel well across vendors) each individually make sense but together keep the breadth metric in place.
- **Credible coverage reporting needs three properties.** Coverage anchored to an architectural failure-mode taxonomy, explicit reporting of which deployment-specific architectural assumptions were probed, and uncertainty disclosure where failure modes are hard to test (e.g. goal-trajectory drift in long-horizon agents, emergent composition failures in multi-agent systems).
- **Architectural failure modes are not yet testable at production scale.** Detecting the goal-oriented case (Series 12) requires stateful trajectory modeling against a formal representation of the authorized objective, and neither exists at production scale today; a credible coverage report says so instead of rounding the gap to a percentage.
- **The OWASP Agentic Security Initiative is moving toward the architectural failure-mode taxonomy.** Series 11 will track the institutional progression toward a published architectural failure-mode standard; it is not yet operationalized in any vendor product at production scale.
