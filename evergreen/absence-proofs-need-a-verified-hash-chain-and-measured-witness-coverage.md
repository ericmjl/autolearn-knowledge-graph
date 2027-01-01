---
type: "evergreen"
title: "Absence proofs need a verified hash chain and measured witness coverage"
created_at: "2027-01-01T06:04:26Z"
updated_at: "2027-01-01T06:04:26Z"
inputs: ["notes-on-how-to-prove-an-ai-agent-did-not-do-something", "reconcile-completion-claims-against-a-ledger-the-agent-did-not-write"]
provenance_urls: ["https://flightrecorder.getingeniousai.com/blog/how-to-prove-ai-agent-did-not-do-something", "https://www.testmuai.com/learning-hub/agent-action-hallucination/", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What substrates count as 'agent-unauthored' for reconciling completion claims, and how do they fail when they are missing entirely?"]
---

# Absence proofs need a verified hash chain and measured witness coverage

Agent synthesis

An agent's claim that it did not act is an opinion until the record system proves both that no record was removed and that every real action leaves a record. In [[notes-on-how-to-prove-an-ai-agent-did-not-do-something|the new source]], integrity is the hash chain: a record deleted between two known records breaks the sequence, because the following record's stored previous-hash points at a hash that is no longer present, and verification fails at the seam. Completeness is the measured coverage rate against independent downstream witnesses, the mail platform's sent log, the processor's settlements, and the CRM's change history, reconciled against the ledger.

With both, an action absent from the ledger and absent from every downstream witness in a period whose coverage reconciles at 100% has nowhere left to hide. The worked example in [[notes-on-how-to-prove-an-ai-agent-did-not-do-something|the new source]] covers a 39,612-record month sealed by a certificate minted before the dispute, with three recorded emails to the disputed domain and a 100%-covering witness showing the same sends. In [[reconcile-completion-claims-against-a-ledger-the-agent-did-not-write|the reconcile-claims note]], the same discipline checks each closing claim against a substrate the agent did not author; negative proof aims that same fact check at what did not happen.

Precision scopes the claim. "The agent sent no email to this customer on these dates" is provable from the ledger plus the mail witness; "the agent never accessed this customer's data" scopes to recorded reads and data system access logs; "nobody at the company did anything" should never be claimed from a ledger. Anchor the window with a certificate minted before the dispute, measure coverage continuously on a weekly cadence, drill one negative for a past month, and write the claim template (scope, window, record count, verification result, coverage, witnesses) before you need it. Close unrecorded channels, such as a personal mailbox or a shared database login, before trusting the negative.

## Where it comes from

- [[notes-on-how-to-prove-an-ai-agent-did-not-do-something|How to Prove an AI Agent Did Not Do Something]]

## What this builds on

- [[reconcile-completion-claims-against-a-ledger-the-agent-did-not-write|Reconcile completion claims against a ledger the agent did not write]]
