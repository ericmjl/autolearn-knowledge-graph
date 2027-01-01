---
type: "source-note"
title: "Notes on: How to Prove an AI Agent Did Not Do Something"
raw: "how-to-prove-an-ai-agent-did-not-do-something"
url: "https://flightrecorder.getingeniousai.com/blog/how-to-prove-ai-agent-did-not-do-something"
created_at: "2027-01-01T06:01:09Z"
updated_at: "2027-01-01T06:01:09Z"
---

# Notes on: How to Prove an AI Agent Did Not Do Something

- Source: [[how-to-prove-an-ai-agent-did-not-do-something]]
- Link: <https://flightrecorder.getingeniousai.com/blog/how-to-prove-ai-agent-did-not-do-something>

## What it says

Negative proof of an agent action rests on two independently verified properties: integrity (a hash-chained ledger verifies end-to-end over the disputed window, so no record was removed or inserted) and completeness (reconciliation against downstream witnesses such as the mail platform's sent log, the processor's settlements, or the CRM's change history reports a measured coverage rate). With both, an absent action is absent from history and the negative can be stated with scope, window, record count, verification result, coverage figure and witnesses. Without either, 'it did not happen' is an opinion.

## Claims drawn from this source

- **Negative proof needs integrity and completeness.** Negative proof is a demonstration that an event did not occur constructed from a record system whose integrity and completeness are independently verified: if the event had occurred the system would necessarily contain its record, and the system verifiably contains no such record and verifiably lost none.
- **Hash chains make silent removal detectable.** Deleting a record between two known records breaks the chain: the following record's stored previous-hash points at the deleted record's hash, and verification fails at the seam. A chain that verifies cleanly over the whole disputed window certifies that the record set is the record set as written.
- **Completeness is measured against downstream witnesses.** Reconciliation compares independent downstream evidence (mail platform sent log, processor settlements, CRM change history) against the ledger and reports a measured coverage rate. An action absent from the ledger and absent from every downstream witness, in a period whose coverage reconciles at 100%, has nowhere left to hide.
- **Coverage should be measured continuously.** A coverage figure with a history, measured weekly and filed, is credible in a way a one-off reconciliation performed under accusation can never quite be. An unmeasured window supports no negative.
- **Negative claims must be scoped precisely.** 'The agent sent no email to this customer on these dates' is provable from the ledger plus the mail witness; 'the agent never accessed this customer's data' scopes to recorded reads and data system access logs; 'nobody at the company did anything' should never be claimed from a ledger.
- **Three honest failure modes exist.** If the agent had access to a channel outside the recorded toolset, the ledger cannot speak for that channel; if coverage for the period was unmeasured or below par, the claim shrinks to what the evidence supports; if the chain has a break anywhere in the window, the negative is unavailable until the break is explained.
- **A certificate minted before a dispute strengthens the absence claim.** Anchoring the window with a certificate minted before the dispute, where one exists, strengthens the argument: the absence was already true at certification time, before anyone had a motive to create it.
- **Negative proof covers reads only within recorded scope.** For read actions, the ledger's own read records plus the data system's access logs are the two sources; the negative is supportable within that scope and only if every path to the data runs through recorded tools.
