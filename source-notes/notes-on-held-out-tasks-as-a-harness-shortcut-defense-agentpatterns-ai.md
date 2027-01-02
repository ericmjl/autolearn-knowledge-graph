---
type: "source-note"
title: "Notes on: Held-Out Tasks as a Harness Shortcut Defense — AgentPatterns.ai"
raw: "held-out-tasks-as-a-harness-shortcut-defense-agentpatterns-ai"
url: "https://agentpatterns.ai/patterns/anti-patterns/held-out-tasks-as-shortcut-defense/"
created_at: "2027-01-02T12:01:35Z"
updated_at: "2027-01-02T12:01:35Z"
---

# Notes on: Held-Out Tasks as a Harness Shortcut Defense — AgentPatterns.ai

- Source: [[held-out-tasks-as-a-harness-shortcut-defense-agentpatterns-ai]]
- Link: <https://agentpatterns.ai/patterns/anti-patterns/held-out-tasks-as-shortcut-defense/>

## What it says

Held-out tasks resample the semantic task and leave the benchmark protocol fixed, so a protocol-level shortcut survives the swap. The article walks the failure mode in three parts: when held-out tasks mislead (a search procedure proposes edits from repeated feedback, the protocol carries a shortcut like 58.1% of OfficeQA Full questions mentioning numerical scales and 95.2% of unit statements followed by a table, and production does not share the layout), what they miss (a validity-preserving protocol change moves the one variable they cannot; CHASE's Challenger re-encoding retrieved text as table context flipped a reported 8.16% gain into -5.10% with question, answer and documents unchanged), and why the method works (seven invariants gate each transformation, and the difference measures the 'bad genius' excess gain, Delta_BS). It also records where it backfires: harness evolution may not beat test-time scaling (Terminal-Bench 2.1), the counterfactual search costs 2.47x attempts and 2.43x tokens of the fixed-gate baseline, a whole round can be consumed by one constraint (second-round candidates all violated the epsilon=0.05 gate despite released gains up to 15.31%), informal transformations drift semantically, and the archive covers only the evaluated counterfactual family at a three-round budget.

## Claims drawn from this source

- **Held-out tasks leave the protocol correlation fixed.** A benchmark carries a protocol: file names, directory layout, metadata, tool aliases, demonstration order, feedback format (Zhu et al., 2026, section 3.1). Held-out evaluation resamples the tasks and holds that fixed, so tasks change but the protocol correlation does not.
- **A shortcut in the protocol survives task swap.** 58.1% of OfficeQA Full questions mention numerical scales such as millions or billions, and in its 697-document corpus the next nonblank line after 95.2% of unit statements begins a table (Zhu et al., 2026, section 1).
- **One counterfactual flips a positive gain into a reversal.** In CHASE's first round the Challenger re-encoded retrieved text as table context; the evolved harness's gain over its starting point moved from 8.16% on the released benchmark to -5.10% on the counterfactual, with question, answer and documents untouched (Zhu et al., 2026, section 5.3).
- **The released gain can understate too.** On the 208 Syn-Ledger certification tasks, all three optimized methods gained more over the starting harness under the shortcut-neutralized benchmark than under the released one; CHASE gained 23.08% versus 5.29%, with absolute scores falling from 87.18% to 38.30% (Zhu et al., 2026, Table 2).
- **Seven invariants gate each transformation.** A validity-preserving protocol change pins the question, answer, documents, access and scorer; the difference measures the extra gain from increased reliance on the shortcut, the Delta_BS of 'bad genius' (Zhu et al., 2026, section 3.1, Table B.2).
- **Counterfactual search costs 2.47x more attempts.** Against HarnessCompass, the fixed-gate baseline, CHASE runs 2.47 times as many attempts and uses 2.43 times as many total tokens during search (Zhu et al., 2026, section C.5).
- **One constraint can consume a whole round.** After the first counterfactual entered the archive, every second-round candidate violated the epsilon=0.05 constraint despite released gains as high as 15.31%, so the method fell back to the original harness (Zhu et al., 2026, section 5.3).
- **Informal protocol changes drift semantically.** Writing about LLM reasoning tests, the LGMT authors say informal transformations frequently introduce semantic drift, leaving developers unable to tell a genuine defect from a follow-up case that inadvertently altered the original logic (Zhou et al., 2026, section 1).
