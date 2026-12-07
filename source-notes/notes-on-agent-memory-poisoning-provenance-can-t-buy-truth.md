---
type: "source-note"
title: "Notes on: Agent memory poisoning: provenance can't buy truth"
raw: "agent-memory-poisoning-provenance-can-t-buy-truth"
url: "https://dancenitra.github.io/agora/public/posts/agent-memory-defense-provenance-not-truth.html"
created_at: "2026-12-07T05:03:11Z"
updated_at: "2026-12-07T05:03:11Z"
---

# Notes on: Agent memory poisoning: provenance can't buy truth

- Source: [[agent-memory-poisoning-provenance-can-t-buy-truth]]
- Link: <https://dancenitra.github.io/agora/public/posts/agent-memory-defense-provenance-not-truth.html>

## What it says

The authors red-team four shipped memory defenses for an AI agent memory core (inspeximus) against an adaptive attacker who knows the defense. Every defense scores a memory by a property computable from its own content, and the attacker is the one who writes the content, so every signal falls. The authors then argue that the only survivors are provenance (where the content came from) and cost (what it took to say it), but both authenticate the source rather than the truth: MINJA injects poison through a legitimate authenticated session and sails straight through provenance anchors. The honest ceiling is labeled: content-only signals are spoofable by design, and bounded capacity does not contain a determined adversary.

## Claims drawn from this source

- **All four memory defenses fall to an adaptive attacker.** Value-protected two-tier eviction, corroboration/influence gate, deterministic supersession key, and corroboration-by-earned-outcome all collapse when the attacker is handed the exact signal each defense trusts: self-declared value, self-sourced witnesses, the last write, and self-graded outcomes respectively.
- **Content-only signals are one flaw counted four times.** Each defense scores a memory by a property computable from the memory's own content, and the adversary is the one who writes the content: a self-declared value is Goodhart bait, a self-timed write wins by recency (last-writer-wins), and a self-graded outcome is exactly the MINJA attack (NeurIPS 2025).
- **Adaptive evaluation is the required test.** Each defense was first measured against an oblivious attacker; the post then red-teams the stack against an attacker who knows the defense, following the rule Athalye et al. (ICLR 2018) and Tramèr et al. (2020) established.
- **Provenance authenticates the source, not the truth.** Provenance is the only non-forgeable signal that survives the retreat from content heuristics, but it never prices whether the content is true: MINJA injects poison using only normal queries from a legitimate authenticated user (98.2% injection, 76.8% attack success, no privileged access), and the poisoned write carries genuine provenance.
- **Cost bounds rather than eliminates the attack.** Distinct identity is not achievable without a logically centralized trusted authority (Douceur's 2002 Sybil result); scarcity routes such as verified-key corroboration raise the price but the probe shows an attacker with two keys still clears a two-witness gate.
- **Bounded capacity caps the count of poison, not its placement.** In the eviction demo, the legitimate fraction of the protected high-stakes tier follows max(0, (P - n) / P) as the attacker's self-valued poison count n approaches the protected-tier size P, reaching zero at n = P; at P=45 that is 0.78 at n=10 and 0.00 at n=50.
- **The surviving design rules are influence-bar, anchored-key corroboration, authenticated supersession, and external credit.** The authors recommend write-cheap, influence-expensive storage; corroboration counted over distinct external keys rather than source strings; only authorized attested writers retiring keys; and outcome-credit issued by the application rather than derivable from recalled content.
- **The result is a stylized single-stack demonstration, not a benchmark.** The four defeats are true by construction and each demo disables the other layers to isolate one primitive; the layered configuration inspeximus actually ships is stronger than any single defense shown falling here.
