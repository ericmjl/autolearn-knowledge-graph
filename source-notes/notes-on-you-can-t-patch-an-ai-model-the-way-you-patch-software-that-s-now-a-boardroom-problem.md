---
type: "source-note"
title: "Notes on: You Can't Patch an AI Model the Way You Patch Software. That's Now a Boardroom Problem. | Pacific Technology Group"
raw: "you-can-t-patch-an-ai-model-the-way-you-patch-software-that-s-now-a-boardroom-problem"
url: "https://www.pacific.london/insights/compaction-smuggling-openai-reasoning-trace-ai-vendor-risk-silent-fix-uk-gdpr-ai-governance-boardroom-frontier-ai-api-security"
created_at: "2026-12-24T14:03:57Z"
updated_at: "2026-12-24T14:03:57Z"
---

# Notes on: You Can't Patch an AI Model the Way You Patch Software. That's Now a Boardroom Problem. | Pacific Technology Group

- Source: [[you-can-t-patch-an-ai-model-the-way-you-patch-software-that-s-now-a-boardroom-problem]]
- Link: <https://www.pacific.london/insights/compaction-smuggling-openai-reasoning-trace-ai-vendor-risk-silent-fix-uk-gdpr-ai-governance-boardroom-frontier-ai-api-security>

## What it says

The article argues that frontier AI models cannot be patched the way conventional software is: vendors can silently change security controls and behaviour between API calls, and organisations relying on those controls have no patch management, no CVSS score, no disclosure timeline, and no obligation to notify downstream users. UK GDPR makes the controller accountable for ongoing verification: Article 28 agreements with AI vendors should require notification of material security-control changes within a defined window (72 hours as a reasonable benchmark), and controllers should run quarterly AI vendor risk reviews, update DPIA documentation for AI-dependent workflows, and detect behavioural drift by re-testing sensitive API call patterns.

## Claims drawn from this source

- **Compaction smuggling bypassed the August mitigations.** Xint researchers disclosed the bypass on 26 October 2026; OpenAI had introduced security mitigations for reasoning trace exposure in August, and compaction smuggling rendered them ineffective within weeks.
- **OpenAI fixed the bypass silently.** OpenAI confirmed the bypass and resolved it on 23 October 2026 with a $6,000 bug bounty, but published no patch notes, filed no CVE, and notified no customers.
- **Frontier AI updates have no patch-management equivalent.** AI model updates, including security changes, carry no CVSS score, no disclosure timeline, and no obligation to notify downstream users.
- **UK GDPR puts ongoing verification on the controller.** Article 28 requires a written contract specifying technical and organisational measures the processor will apply; the Article 5(2) accountability principle places the burden of demonstrating compliance on the controller, not the processor.
- **Contracts should require notification within a defined window.** Article 28 agreements with AI API vendors should require notification of any material change to security controls within a defined window, with 72 hours as a reasonable benchmark consistent with the ICO breach notification standard, and should specify retention, access controls, and retention of reasoning traces, embeddings, or intermediate model outputs.
- **Organisations should run AI-specific vendor risk reviews.** Risk reviews should run quarterly at minimum, examine the vendor's published model cards, safety evaluations, and disclosed incidents, and test sensitive API call patterns internally to detect behavioural drift where a model responds differently to the same prompt after an update.
- **Remediation has three components.** Review existing Article 28 agreements against change notification, update DPIA documentation to reflect the possibility that vendor security controls change without notice, and introduce AI-specific vendor risk criteria into supplier review processes separate from standard SaaS reviews.
