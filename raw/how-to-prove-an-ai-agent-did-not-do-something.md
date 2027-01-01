---
type: "raw-source"
title: "How to Prove an AI Agent Did Not Do Something"
url: "https://flightrecorder.getingeniousai.com/blog/how-to-prove-ai-agent-did-not-do-something"
url_aliases: []
url_sha256: "c6b1fc5bbaa15480"
fetched_at: "2027-01-01T06:00:49Z"
fetch_status: "ok"
added: "2027-01-01T06:00:49Z"
---

# How to Prove an AI Agent Did Not Do Something

- What this is: Web page from Agent Flight Recorder, dated 2026-11-14.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: What substrates count as 'agent-unauthored' for reconciling completion claims, and how do they fail when missing?
- Link: <https://flightrecorder.getingeniousai.com/blog/how-to-prove-ai-agent-did-not-do-something>

---

Blog · ← All posts
How to Prove Your AI Agent Did NOT Do Something: Negative Proof From a Verified Ledger
By the Ingenious AI team · Published: November 14, 2026 · Reviewed: November 14, 2026 · 7 min read
The short answer: You prove an agent did not do something with two measured properties together: integrity (the ledger's hash chain verifies end-to-end over the period, so no record was removed or inserted) and completeness (reconciliation against downstream systems shows every real action has a record, so an unrecorded action would have been caught). With both, an action absent from the ledger is absent from history — a conclusion you can state, sign, and let the other side verify. With either missing, 'it didn't happen' is an opinion.
Replay a recorded agent incident free → Step through a real recorded run in the replay view, or paste ledger records into the public verifier and get a VERIFIED/BROKEN verdict in seconds — no signup.
The hardest sentence in incident work is the negative: our agent did not send that email, did not approve that loan, did not delete that file. Positives are easy — produce the record. Negatives seem to demand proving a universal, and teams retreat into 'we have no record of it', which every skeptic correctly hears as 'we might not have recorded it'.
Negative proof is nonetheless achievable, and it is one of the strongest reasons to run a serious ledger. It rests on two pillars that this guide builds carefully: a chain whose verification makes silent removal detectable, and a coverage measurement that makes silent non-recording detectable. Together they convert absence of evidence into evidence of absence — legitimately, this time.
What is negative proof? a demonstration that an event did not occur, constructed from a record system whose integrity and completeness are independently verified: if the event had occurred, the system would necessarily contain its record; the system verifiably contains no such record and verifiably lost none; therefore the event did not occur. Each 'verifiably' is load-bearing — remove one and the argument collapses back to assertion.
Pillar one: integrity makes removal visible
Suppose the disputed action, if it happened, would sit in the ledger between two known records. In a hash chain, deleting it breaks the sequence: the following record's stored previous-hash would point at the deleted record's hash, which is no longer present, and verification fails at the seam. Inserting a cover story breaks it too, from the other direction. So a chain that verifies cleanly over the whole disputed window certifies that the record set is the record set as written — nothing plucked out after the fact to manufacture an absence.
Anchor the window with a certificate minted before the dispute, where one exists, and the argument strengthens again: the absence was already true at certification time, before anyone had a motive to create it.
Pillar two: completeness makes non-recording visible
The skeptic's remaining move is 'maybe it happened but was never logged'. Completeness answers it empirically: reconciliation compares independent downstream evidence — the mail platform's sent log, the processor's settlements, the CRM's change history — against the ledger, and reports a measured coverage rate. If the agent really sent that email, the mail platform (a witness neither party controls) would show it, and the reconciliation would either match it to a ledger record or flag an omission. An action absent from the ledger and absent from every downstream witness, in a period whose coverage reconciles at 100%, has nowhere left to hide.
This is why coverage is worth operating continuously rather than estimating during a dispute: a coverage figure with a history — measured weekly, filed, boring — is credible in a way a one-off reconciliation performed under accusation can never quite be.
Scoping the negative: exactly what is being disproved
State the negative claim precisely, because the proof's strength depends on its scope. 'The agent sent no email to this customer on these dates' is provable from the ledger plus the mail witness. 'The agent never accessed this customer's data' scopes to the agent's recorded reads and the data system's access logs. 'Nobody at the company did anything' scopes beyond any ledger and should never be claimed from one. Precision is not hedging; it is what makes the claim checkable, and checkable claims are the ones that end disputes.
Include the machinery in the statement: the window, the record count, the verification result, the coverage figure for the period, and the witnesses reconciled. A negative proof is a small audit report, and it should read like one — methods first, conclusion last.
Where negative proof fails honestly
Three honest failure modes deserve naming. If the agent had access to a channel outside the recorded toolset (a personal mailbox, a direct database login shared with humans), the ledger cannot speak for that channel — close such routes or scope the claim around them. If coverage for the period was unmeasured or below par, say so and let the claim shrink to what the evidence supports. And if the chain has a break anywhere in the window, the negative for that window is simply unavailable until the break is explained; claiming it anyway converts a records problem into a credibility one.
Naming these limits in your own report, before the other side finds them, is not weakness — it is the behavior that makes your positives believed too.
Five actions you must take today
Negative proof is a capability you build in peacetime. Its components:
- Close unrecorded channels. Inventory every route by which the agent could act outside the recorded toolset and eliminate or explicitly scope each one.
- Measure coverage continuously. Weekly reconciliation against downstream witnesses, filed with figures — the dispute-day version of you needs a history, not a first attempt.
- Mint certificates on rhythm. Period-close anchors mean a future absence claim is provable as of a date before the dispute existed.
- Drill one negative. Pick a plausible false accusation against a past month and produce the negative-proof packet for it; time it, file it, fix what was slow.
- Write the claim template now. Scope, window, record count, verification result, coverage, witnesses — the skeleton waits in the incident folder, not in someone's head.
Worked example: the email the agent never sent
A customer of fictional B2B platform MetricNest escalated with a screenshot: an email, apparently from MetricNest's support agent, promising a contract term the company never offers. The customer's claim was specific — sent on the 14th, from the agent — and commercially pointed, since honoring it would cost real money.
MetricNest's packet answered in layers. The agent's ledger for the month — 39,612 records — verified end-to-end with no break, and the month had closed under a Tamper-Seal certificate minted on the 1st of the following month, before the claim. Interrogation enumerated every email action to that customer's domain in the window: three, all cited by record, none containing the promised term. The mail platform — the independent witness — reconciled at 100% coverage for the period and showed the same three sends, with its own message IDs matching the ledger's.
The screenshot's email existed in neither system. Presented with the packet, the customer's own IT team traced it to a lookalike domain in their spam quarantine — a phishing attempt that had borrowed the agent's name. The negative held because it was never a bare assertion: it was a verified chain, a measured coverage, and a witness, agreeing.
Sources
- NIST FIPS 180-4, Secure Hash Standard (2015) — the SHA-256 specification every hash-chain link described here is computed with
- NIST SP 800-92, Guide to Computer Security Log Management (2006) — the federal guidance on building and keeping security log infrastructures
- Agent Flight Recorder documentation (2026) — first-party documentation of the ledger, verification, replay and export mechanics described here
FAQ
Isn't 'absence of evidence is not evidence of absence' a rule?
It is a rule about unexamined absences. When a system is designed so that the event, if real, must leave a trace — and the system's integrity and completeness are themselves verified — then a properly searched absence is genuine evidence. Flight recorders work this way in aviation: 'the tape shows no such input, and the tape is verified complete' closes questions. The work is in earning the two 'verified's; the logic, once earned, is sound.
What coverage rate is good enough to support a negative claim?
There is no universal threshold; the claim should carry its number and let the reader judge. In practice, a reconciled 100% over the disputed window is the clean case; 99.8% with the residue enumerated and demonstrably unrelated to the disputed action class still supports a scoped negative. An unmeasured window supports none — which is the operational argument for measuring continuously.
Can negative proof work for read actions, like 'the agent never saw this data'?
Harder, because reads leave fewer downstream witnesses. The ledger's own read records plus the data system's access logs are the two sources; if the agent's only path to the data is through recorded tools and the data system's logs reconcile with the ledger, the negative is supportable within that scope. Where an unrecorded read path exists, close it or scope the claim to exclude it — precision again.
What if the other side refuses to accept our verification?
They do not have to accept your run of it: verification and the reconciliation method are re-runnable by their own experts on the exported records and the witnesses' own exports. Offer exactly that — data, method, and the public verifier — and let independence do the persuading. A proof that requires trusting the prover is a claim; a proof the skeptic can re-execute is a conclusion.
How far back can a negative be proved?
As far back as your verified, reconciled history reaches — which is set by when you started recording with integrity and coverage, and by retention. This is the quiet argument for starting the ledger before you need it and keeping it for years: every month of verified history is a month in which negatives, not just positives, are provable, and disputes have a way of choosing old months.
Start logging your agents free → The free tier gives you the full hash-chained ledger for 1 agent and 1,000 actions a month, with chain verification and replay included.
