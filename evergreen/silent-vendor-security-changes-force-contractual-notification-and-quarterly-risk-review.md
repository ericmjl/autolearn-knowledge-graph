---
type: "evergreen"
title: "Silent vendor security changes force contractual notification and quarterly risk review"
created_at: "2026-12-24T14:14:30Z"
updated_at: "2026-12-24T14:14:30Z"
inputs: ["notes-on-you-can-t-patch-an-ai-model-the-way-you-patch-software-that-s-now-a-boardroom-problem", "reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants"]
provenance_urls: ["https://www.pacific.london/insights/compaction-smuggling-openai-reasoning-trace-ai-vendor-risk-silent-fix-uk-gdpr-ai-governance-boardroom-frontier-ai-api-security", "https://developers.openai.com/api/docs/guides/reasoning", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["After per-call boundary checks patch the reported path, how do vendors — or auditors — close the class-level weakness in server-side steps that read decrypted reasoning?"]
---

# Silent vendor security changes force contractual notification and quarterly risk review

Agent synthesis

Per-call boundary checks close the reported path, but they do not close the class, because vendors can silently change security controls between API calls. Closing the class takes a governance layer outside the API: contracts that require notification of silent security changes and scheduled reviews that detect what changed.

According to [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|the reasoning safeguards note]], every containment mechanism is a per-call check, each of which survives only while the next surface stays inside it, and a server-side step that reads decrypted reasoning is a fresh perimeter that no one point fix closes. According to [[notes-on-you-can-t-patch-an-ai-model-the-way-you-patch-software-that-s-now-a-boardroom-problem|the PTG source]], OpenAI fixed compaction smuggling on 23 October 2026 with a $6,000 bounty and published no patch notes, no CVE, and no customer notification, and frontier AI updates carry no equivalent of software patch management, no CVSS score, no disclosure timeline, no obligation to notify downstream users.

Each check is re-derived at each call, and the class of attack survives any one fix. In [[notes-on-you-can-t-patch-an-ai-model-the-way-you-patch-software-that-s-now-a-boardroom-problem|the PTG source]], the governance layer is what closes that residual gap: Article 28 agreements that require notification within a defined window, 72 hours as a reasonable benchmark, quarterly AI-specific vendor risk reviews examining model cards, safety evaluations, and disclosed incidents, internal testing of sensitive API call patterns to catch behavioural drift, DPIA updates that document compensating controls, and data minimisation at the API boundary. UK GDPR Article 5(2) puts the burden of demonstrating compliance on the controller, so a vendor's silence is not a defence.

Under UK law, the obligation to keep track of what an AI vendor has become sits with the organisation using it. Require contractual notification of security-control changes, review the vendor quarterly, re-test sensitive call patterns on a schedule, and keep personal data out of the API unless the use case genuinely requires it. (see: [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|per-call boundary checks are not class-level invariants]])

## Where it comes from

- [[notes-on-you-can-t-patch-an-ai-model-the-way-you-patch-software-that-s-now-a-boardroom-problem|You Can't Patch an AI Model the Way You Patch Software. That's Now a Boardroom Problem. | Pacific Technology Group]]

## What this builds on

- [[reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]]
