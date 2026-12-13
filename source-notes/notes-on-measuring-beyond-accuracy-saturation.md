---
type: "source-note"
title: "Notes on: Measuring Beyond Accuracy Saturation"
raw: "measuring-beyond-accuracy-saturation"
url: "https://www.howardism.dev/articles/measuring-beyond-accuracy-saturation"
created_at: "2026-12-13T13:04:09Z"
updated_at: "2026-12-13T13:04:09Z"
---

# Notes on: Measuring Beyond Accuracy Saturation

- Source: [[measuring-beyond-accuracy-saturation]]
- Link: <https://www.howardism.dev/articles/measuring-beyond-accuracy-saturation>

## What it says

When a benchmark's headline accuracy saturates, the field's default response is retire-and-replace: build a harder successor. The authors of this study argue that reflex serves mostly model developers chasing relative accuracy and misses the larger question: whether the benchmark still carries signal. Their central thesis is that accuracy saturation does not imply the benchmark has run out of signal. Even once accuracy can no longer separate top agents, six other measurable dimensions still can: construct validity, reliability, efficiency, model-vs-scaffold contribution, and human-agent collaboration uplift. The prescription is to decouple accuracy saturation from benchmark saturation: keep the benchmark, re-instrument it. They demonstrate this on CORE-Bench Hard, a task benchmark that asks agents to reproduce a published paper's results from only a README, code, and data. Log analysis found 15 task-level errors and 20 exploitable shortcuts across the original tasks, and after corrections the new suite still saturates at 100% for the top agent, with the next four tied near 97.4%. Accuracy stays useless for separating models; the other axes still separate them.

## Claims drawn from this source

- **Accuracy saturation does not imply benchmark saturation.** The authors argue that when top agents post statistically indistinguishable accuracies near the ceiling, retire-and-replace serves model developers but fails researchers and downstream developers, who need to know how well an agent actually solves a real task. The proposed fix is to decouple the two: do not retire a saturated benchmark, re-instrument it instead.
- **Saturation surfaces construct-validity threats that hidden weaker agents never exposed.** Applying automated and manual log analysis with rubrics to the 45 original CORE-Bench Hard tasks plus 27 new candidates, the authors found 15 task-level errors (wrong ground truths, malformed questions, grading errors, unsolvable tasks) and 20 tasks with exploitable shortcuts such as reading a pre-computed value out of a static artifact instead of reproducing it.
- **Corrections do not end saturation.** After the validity fixes, the repaired CORE-Bench v1.1 suite (39 tasks) still shows the top agent at 100% and the next four at ~97.4%; on the out-of-distribution suite (19 tasks, structure fixed, field shifted), the top five of twelve Codex CLI agents are again statistically indistinguishable. Saturation persists as a lens that reveals validity threats.
- **Accuracy-tied agents differ sharply on reliability and how much they trust themselves.** Across five Codex CLI agents, outcome consistency rises with accuracy (correlation ≈ +0.94) and resource consistency rises with accuracy (≈ +0.95). Mean empirical pass rate is 93% while mean self-reported confidence is only 32.1%, and no agent beats random at telling its own correct runs from incorrect ones (discrimination AUROC ≈ 0.51–0.64).
- **Efficiency separates accuracy ties.** Plotted against token usage and dollar cost, GPT-5.3-Codex (medium) is the most efficient high-accuracy agent: at the same 97.4% accuracy as GPT-5.4 (high) it costs roughly 60% less. Tokens and dollars tell different stories, driven by provider pricing and caching behavior.
- **Model and scaffold are not cleanly separable.** Opus 4.5 scores 82.1% on both CORE-Agent and OpenCode scaffolds yet the two scaffolds disagree on 31% of capsules. An oracle router that picks the best scaffold per task reaches 100% for both Opus 4.5 and GPT-5.4. Scaffolds that diagnose a root cause and patch succeed 95.2% of the time (n=269) versus 67.8% for those that rewrite from scratch (n=59).
- **Agent collaboration more than halves reproduction time.** In a randomized study with five evaluators reproducing results from 20 papers (50 experiments, 3-hour limit, blinded), collaborative sessions lasted 2.11× longer than manual ones (clustered SE 0.09, two-sided p ≈ 0.00176), and 19 of 25 collaborative runs were completed fully autonomously.
