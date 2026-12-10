---
type: "evergreen"
title: "A held-out gain counts only if it clears a matched-budget baseline"
created_at: "2026-12-10T03:23:22Z"
updated_at: "2026-12-10T03:23:22Z"
inputs: ["notes-on-paper-page-rethinking-the-evaluation-of-harness-evolution-for-agents", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle"]
provenance_urls: ["https://huggingface.co/papers/2607.12227", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How does a held-out oracle compare to train-selected selection when an agent evolves a harness on cheap traces?"]
---

# A held-out gain counts only if it clears a matched-budget baseline

Agent synthesis

A held-out gain only earns trust once the evolved harness clears a matched-budget test-time scaling baseline on the same split. The mechanism stacks two controls in series: according to [[notes-on-paper-page-rethinking-the-evaluation-of-harness-evolution-for-agents|the new source note]], searching and reporting on the same benchmark conflates adaptation with design, so gains must be tested against parallel sampling and sequential refinement under equal feedback and inference budgets; and according to [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|the held-out oracle note]], the oracle stays outside the loop as the post-selection gate and never steers the search.

The evidence is a flat result hiding behind a training gain. [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|The oracle note]] reports that on Terminal-Bench 2.1 the evolved harness trails Parallel Sampling (67.4 pass@1 against 72.3) and Sequential Refinement at pass@5 (79.0 against 87.1), and that the regret audit places the judge at a 50.0% harness where an oracle over the same candidates reaches 64.0%. Those gaps are exactly what the matched baseline exists to expose: without the baseline on the same split, a pass@1 delta on search tasks reads as design when it is search depth.

The rule the two inputs together give is that the held-out split is a measurement instrument, not a verdict. An evolved harness earns a ship only if it clears the budget-matched reference on held-out tasks; if it fails to beat that reference, the gain was depth in the search, not reusable design. Run the evolution loop, then the matched baseline, then both on the same held-out split, and block the release when the verdict is flat.

## Where it comes from

- [[notes-on-paper-page-rethinking-the-evaluation-of-harness-evolution-for-agents|Paper page - Rethinking the Evaluation of Harness Evolution for Agents]]

## What this builds on

- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]
