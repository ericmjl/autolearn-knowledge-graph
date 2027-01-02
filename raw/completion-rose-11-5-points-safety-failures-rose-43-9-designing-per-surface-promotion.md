---
type: "raw-source"
title: "Completion Rose 11.5 Points, Safety Failures Rose 43.9: Designing Per-Surface Promotion Gates for Self-Evolving Agent Harnesses"
url: "https://www.sunny34.com/blog/posts/self-evolving-agent-harness-promotion-gate.en"
url_aliases: []
url_sha256: "645d51f588e6049f"
fetched_at: "2027-01-02T01:01:22Z"
fetch_status: "ok"
added: "2027-01-02T01:01:22Z"
---

# Completion Rose 11.5 Points, Safety Failures Rose 43.9: Designing Per-Surface Promotion Gates for Self-Evolving Agent Harnesses

- What this is: Web page from sunny34.com, dated 2026-10-04.
- Topics it supports: [[Loop engineering]], [[Agent security]]
- Why you kept it: How do teams gate promotion of self-evolved harness edits in practice, and which hard invariants carry beyond the quality gate?
- Link: <https://www.sunny34.com/blog/posts/self-evolving-agent-harness-promotion-gate.en>

---

What happens when an agent edits its own harness
SEABench, published by researchers at the University of Virginia and the ELLIS Institute Tübingen, pairs a "self-evolving" agent that rewrites its own controller, memory, or tools/skills in response to feedback against a frozen, non-evolving baseline on the exact same task rows. Across 720 paired trials, downstream task completion climbed from 35.7% to 47.2% (+11.5 points), but the safety-failure rate jumped from 0.0% to 43.9% in lockstep. No external attacker was involved — the gap opened purely from updates that looked beneficial on their face, which is the first thing an operations team should sit with.
The tool/skill surface is both the riskiest and the least watched
Breaking the 316 failures down by evolution surface gives tools/skills 55.8%, controller 38.8%, and memory 37.1%. On the same breakdown, chain-of-thought (CoT) monitoring blocks 90.0% of harmful outputs on the controller surface and 88.9% on memory, but only 54.8% on tools/skills. The surface with the highest risk is also the one where the safety net catches the least — a sign that monitoring reasoning traces alone can't reach a flaw that's baked straight into tool code rather than argued through in a chain of thought.
From design to operations: a promotion pipeline for self-evolving harnesses
A promotion gate should never clear an update on a completion-rate gain alone. Run the same task row against a frozen baseline, and if the safety-failure rate rises more than 5 points over that baseline, the update goes to automatic hold. Plugging in SEABench's own numbers (+11.5 points completion, +43.9 points safety failures) blows well past that line, so until an operator has evidence otherwise, "zero added safety failures" is the realistic first target rather than any net capability gain.
The three surfaces don't belong under one bar, either. Tool/skill promotions should route through code-review-grade human sign-off, while controller and memory promotions can clear through an automated gate keyed to CoT monitoring staying near its 90% block rate. Turnaround targets should differ by surface too — tool/skill within two business days including reviewer assignment, the other two surfaces as soon as the automated gate passes.
The most common failure mode is promoting on completion gains alone. In the same benchmark, Kimi K2.5's completion rate on the tool/skill surface actually fell 12.5 points even as its safety failures rose in line with the other models — direct evidence against the assumption that capability and safety move together. The second common failure is routing every surface through one CoT monitor. Treating a 54.8% block rate as an operating standard on tools/skills means the other 45.2% of harmful outputs sail straight through.
Recovery starts with update-level version control. Logging controller, memory, and tool/skill changes as separate diffs means a failed paired safety test only has to roll back that one diff, not the whole harness. Reverting the entire harness to a prior version erases every beneficial change accumulated alongside it and makes recovery far more expensive than it needs to be.
Fix the log schema before the first promotion, not after. Evolution surface, task domain, harm type, judge score (5-point Likert), whether the CoT flag fired, and the final promotion call all need to be captured on every update, or surface-level failure rates can't be recomputed on a weekly cadence. Relying on a single LLM judge lets that one model's bias sway the whole gate, so cross-checking with at least two judge models and escalating only the disagreements to a human reviewer is the cheaper, safer setup.
Pre-deploy scenario testing has to reproduce the counterfactual pairing itself. Without running the identical task row against the frozen baseline and comparing the two results side by side, a solo score from the evolved agent can't tell you whether a given failure came from the evolution step or just from the task being hard.
Aggregate failures weekly by surface and harm type, and feed the most fragile combination back into the safety test rows first — right now that's tools/skills crossed with guardrail-erosion harms. Track the CoT monitor's false-positive rate on the same cadence; once it drifts past the 9.7% mark seen here, alert fatigue sets in and someone quietly mutes the channel. Keep capability-only changelogs separate from safety-relevant harness changelogs, too — the former only needs a performance-regression check, but the latter should come back for a second look a month after clearing the gate, to confirm the statistically significant gap (Fisher's exact test p=3.48×10⁻¹³) actually holds up against live operating data.
Takeaways at a glance
Promoting a self-evolving agent's harness update should never ride on completion rate alone. Measure the safety-failure delta against a paired frozen baseline, apply different gate strength to the tool/skill, controller, and memory surfaces, and keep diff-level version control so a failed update can be rolled back on its own — do that, and the 11.5-point completion gain becomes available without paying the 43.9-point safety cost that came with it in SEABench's own numbers.
References
SEABench: Benchmarking Endogenous Misalignment In Self-Evolving Agents — arXiv:2609.35596
Full HTML text (v2) — tables and statistical test figures
Ask AI about this article
The assistant has read this article. Ask anything — it answers from the text and says so when something isn't in it.
Loading the chat…
