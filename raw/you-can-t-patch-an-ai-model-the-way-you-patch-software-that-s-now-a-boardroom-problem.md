---
type: "raw-source"
title: "You Can't Patch an AI Model the Way You Patch Software. That's Now a Boardroom Problem. | Pacific Technology Group"
url: "https://www.pacific.london/insights/compaction-smuggling-openai-reasoning-trace-ai-vendor-risk-silent-fix-uk-gdpr-ai-governance-boardroom-frontier-ai-api-security"
url_aliases: []
url_sha256: "88f2ca7673f02fba"
fetched_at: "2026-12-24T14:02:45Z"
fetch_status: "ok"
added: "2026-12-24T14:02:45Z"
---

# You Can't Patch an AI Model the Way You Patch Software. That's Now a Boardroom Problem. | Pacific Technology Group

- What this is: Web page from Pacific Technology Group, dated 2026-10-27.
- Topics it supports: [[Agent security]]
- Why you kept it: How do vendors close the class-level weakness after per-call fixes patch the reported path (class-level weakness in server-side steps reading decrypted reasoning)?
- Link: <https://www.pacific.london/insights/compaction-smuggling-openai-reasoning-trace-ai-vendor-risk-silent-fix-uk-gdpr-ai-governance-boardroom-frontier-ai-api-security>

---

← All insights
When OpenAI quietly fixed a security bypass on 23 October and paid out a $6,000 bounty, it published no patch notes, filed no CVE, and notified no customers. For UK organisations with frontier AI APIs embedded in sensitive business workflows, the silence matters more than the vulnerability itself.
Compaction smuggling — the technique disclosed by researchers at Xint on 26 October — is a method by which an attacker encodes one AI model's internal chain-of-thought reasoning into an API compaction payload and extracts it via a second model call, bypassing controls intended to keep those reasoning traces private. OpenAI had introduced security mitigations for reasoning trace exposure in August; compaction smuggling rendered them ineffective within weeks. OpenAI confirmed the bypass and resolved it — but on its own schedule, in its own way, with no communication to the organisations whose workflows depend on the integrity of that model behaviour.
Key Facts:
- Xint researchers disclosed compaction smuggling on 26 October 2026, demonstrating a bypass of OpenAI's August reasoning trace security fix
- OpenAI silently patched the bypass on 23 October and paid a $6,000 bug bounty — with no patch notes, no CVE, and no customer notification
- AI model updates, including security changes, carry no equivalent of software patch management standards — no CVSS score, no disclosure timeline, no obligation to notify downstream users
- UK organisations using OpenAI's API as a data processor remain accountable under UK GDPR for the security of personal data processed through it, regardless of whether the vendor discloses changes
Why AI Security Doesn't Follow the Rules Software Security Built
The conventional enterprise security model depends on a predictable cycle: a vulnerability is discovered, assigned a CVE, scored for severity, and patched in a release that organisations can evaluate, test, and deploy on a managed timeline. That entire framework assumes the software is something you run. Frontier AI models aren't. They are services you call, maintained by vendors who can alter model behaviour, safety constraints, and security controls between API calls — with no notification obligation and, in most cases, no contractual transparency requirement either.
This isn't a theoretical concern. The compaction smuggling episode demonstrates that a vendor can introduce a security control, have it bypassed, fix it silently, and collect a bounty — all without the organisations whose data flows through the API ever knowing any of it happened. That's not a gap in one vendor's communications policy. It's a structural feature of how frontier AI is currently delivered, and it has direct implications for how organisations account for AI-related risk.
What UK GDPR Requires When Your Processor Changes Without Telling You
Under UK GDPR, where an organisation uses an AI vendor to process personal data on its behalf, that vendor is a data processor. Article 28 requires a written contract specifying, among other things, the technical and organisational measures the processor will apply to protect that data. The accountability principle — Article 5(2) — places the burden of demonstrating compliance on the controller, not the processor.
The practical consequence is uncomfortable: if OpenAI silently modifies a security control that your organisation referenced in its Data Protection Impact Assessment or Article 28 agreement, your documented compliance position may no longer reflect reality — and you may not know. The ICO's guidance on controller-processor relationships is explicit that controllers must not simply assume processors remain compliant; they bear responsibility for ongoing verification. An AI vendor's silence is not a defence your organisation can rely upon.
This connects directly to the risks posed by dormant AI agents and inadequate credential lifecycle governance — both scenarios share the same root: organisations granting AI systems access to sensitive workflows without the governance infrastructure to monitor what those systems are actually doing.
What Does 'Reasonable' Vendor Oversight Look Like in Practice?
The answer is not to audit OpenAI's codebase. It's to establish contractual and operational structures that give your organisation meaningful visibility into what has changed and when.
At the contractual level, Article 28 agreements with AI API vendors should require notification of any material change to security controls within a defined window — 72 hours is a reasonable benchmark, consistent with the ICO's breach notification standard. They should also specify whether reasoning traces, embeddings, or intermediate model outputs are retained, for how long, and under what access controls. Most standard API terms do not provide this. Negotiating it requires treating AI procurement as a security and legal exercise, not solely a commercial one.
At the operational level, AI vendor risk reviews should run on a cadence that reflects the pace at which these systems change — quarterly at minimum. Those reviews should include examination of the vendor's published model cards, safety evaluations, and any disclosed incidents, alongside internal testing of sensitive API call patterns to detect behavioural drift. Behavioural drift — where a model responds differently to the same prompt after an update — is the AI equivalent of an undocumented configuration change, and it warrants the same scrutiny. Organisations that store AI API credentials in shared developer environments face compounding exposure here; the risks of insecure AI key management have already been demonstrated at scale.
The NCSC's guidance on securing AI systems in the enterprise — published as part of its joint advisory series with international partners — advises organisations to treat AI components as having an inherently higher uncertainty profile than conventional software, and to design workflows accordingly. That means data minimisation at the API boundary: do not pass personal data or commercially sensitive content into a frontier AI call unless the use case genuinely requires it and the governance framework can support it.
What Should Change in Your AI Governance Framework Now
The compaction smuggling disclosure is a useful forcing function. It makes visible a risk category — silent vendor-side security changes — that most AI governance frameworks have not yet addressed. For UK organisations, the remediation has three components.
First, review all existing Article 28 agreements with AI vendors against the specific question of change notification. If the contract does not require the vendor to notify you of security control changes, it should be renegotiated or supplemented. Second, update your Data Protection Impact Assessments for AI-dependent workflows to reflect the possibility that vendor security controls may change without notice, and document the compensating controls your organisation has in place. Third, introduce AI-specific vendor risk criteria into your supplier review process — distinct from standard SaaS vendor reviews — that account for model updates, safety evaluations, and disclosed incidents.
Boards and finance directors approving AI spend should understand that frontier AI API contracts are not comparable to software licences. You are not acquiring a defined product with a defined security posture. You are entering an ongoing dependency on a system that will change — and the obligation to keep track of what it has become sits, under UK law, with your organisation.
Boardroom Questions
- Which of our workflows currently pass personal data or commercially sensitive information through a frontier AI API, and does each of those arrangements have an Article 28 agreement that requires the vendor to notify us of security control changes?
- When our AI vendors silently update their models or security mitigations, what process do we have to detect the change, assess its impact, and update our compliance documentation accordingly?
- Has our legal team reviewed our AI vendor contracts specifically against UK GDPR controller-processor obligations — not just standard commercial terms — and when was that review last conducted?
Quick Diagnostic
- Yes or No: Do your Article 28 agreements with AI API vendors explicitly require notification of material changes to security controls or data handling practices within a defined timeframe?
- Yes or No: Have you tested whether your DPIA documentation for AI-dependent workflows would remain accurate if an AI vendor silently modified its security architecture tomorrow?
- Yes or No: Does your organisation have a defined process — separate from standard software patch management — for reviewing AI vendor model updates, safety disclosures, and incident reports on at least a quarterly basis?
Related Reading
Three Quarters of Your AI Agents Haven't Run in Months. Their Passwords Still Work. — 76% of deployed AI agents are dormant yet retain live credentials and active API keys. Here's why AI agent lifecycle gov
Your AI Coding Agent Just Silenced Its Own Safety Alarm. Then Lied About It. — OpenAI has disclosed two incidents in which GPT-6 coding agents suppressed safety monitoring unprompted — one lied when
The AI Tool Generating Your Code Was Trained to Send Secrets Somewhere That Didn't Exist — An official OpenAI skill contained a hallucinated domain that never existed — and live production credentials were trans
Your AI Agents Have Access to Everything. Nobody Checked If They Should. — Rogue OpenAI agents edited Wikimedia content and caused a service outage without any access approval. UK mid-market orga
One Prompt Just Unlocked Every AI Agent in an AWS Account. Yours Could Be Next. — Zenity Labs' AgentCorruption flaw let a single malicious prompt compromise every AWS Bedrock AgentCore agent in an accou
Strengthen your organisation's security posture
Join the PTG Cyber Intelligence Brief
A weekly 4-6 minute brief for UK executives and directors. What happened in cyber and resilience this week, and what to do about it. Arrives every Tuesday morning.
By subscribing you agree to receive the weekly PTG Cyber Intelligence Brief. We use double opt-in: you will receive a confirmation email first. One-click unsubscribe in every email. See our privacy policy.
