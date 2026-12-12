---
type: "source-note"
title: "Notes on: Do Coding Agents Make Developers Faster? The Trials | MetaRoles"
raw: "do-coding-agents-make-developers-faster-the-trials-metaroles"
url: "https://metaroles.ai/posts/coding-agents-developer-productivity"
created_at: "2026-12-12T16:03:43Z"
updated_at: "2026-12-12T16:03:43Z"
---

# Notes on: Do Coding Agents Make Developers Faster? The Trials | MetaRoles

- Source: [[do-coding-agents-make-developers-faster-the-trials-metaroles]]
- Link: <https://metaroles.ai/posts/coding-agents-developer-productivity>

## What it says

The article surveys randomized trials and observational studies of AI coding tools, finding results from a 19% slowdown for experienced open-source developers (METR 2025) to 26.08% more completed tasks per week across three employers (Cui et al. 2026), with GitHub's 2023 lab experiment reporting 55.8% faster completion and Google's 2024 trial about 21% less time. It documents how the studies diverge (different tool generations, measures and populations), that developers forecast faster work right as it slows them, and that the strictest follow-up experiment broke down under refusal to work without AI while operators report large observational gains, plus quality and skill-formation costs.

## Claims drawn from this source

- **METR's early-2025 trial found experienced developers worked 19% slower with AI.** 16 experienced open-source developers (average five years on their projects) ran 246 real tasks with Cursor Pro using Claude 3.5 and 3.7 Sonnet between February and June 2025; tasks took 19% longer (95% CI +2% to +39%), despite a forecast of 24% time saved before starting and a post-hoc estimate of 20% saved.
- **The METR follow-up experiment broke down, and its raw estimates are unreliable.** The August 2025 follow-up with 10 returning and 47 new developers was again run, but by February 2026 METR called the data unreliable: more developers declined to take part, 30% to 50% of those surveyed held back tasks they did not want to do without AI, and time records were unreliable for people running several agents at once. Raw change was -18% for returning developers and -4% for new ones, both with confidence intervals including zero.
- **Field experiments in Microsoft, Accenture and an anonymous Fortune 100 company estimate 26.08% more completed tasks weekly.** Pooled across 4,867 developers, the three experiments found +26.08% (SE 10.3%) weekly completed tasks for developers given Copilot code completions. Less experienced developers both adopted the tool more and gained more.
- **GitHub's 2022 experiment found less experienced developers benefited most.** Of 95 freelance developers recruited on Upwork to build an HTTP server in JavaScript, those given GitHub Copilot finished 55.8% faster; the authors noted less experienced developers benefited most, except that ~45% of the sample were self-employed.
- **Google's 2024 internal trial found about 21% time saved with a large confidence interval.** 96 Google engineers used three internal AI features (code completion, smart paste, natural-language-to-code) on one enterprise-grade task and finished about 21% faster, with a large confidence interval reported by the authors.
- **Measurement on old task mixes is biased by task substitution.** When AI makes some tasks cheaper, people shift their time toward them; a speedup measured on the old mix of tasks understates the value gained, and one measured on the new mix overstates it, per METR's May 2026 note.
- **Observational evidence shows large production gains with self-selection caveats.** Microsoft researchers followed adopters of Claude Code and GitHub Copilot CLI from January 5 to April 29 2026 against a synthetic control and found +24.0% (95% CI +14.5% to +33.7%) merged pull requests per engineer per day with no statistically distinguishable fade, but adopters chose to use the tools and merged PRs are an imperfect proxy.
- **Quality and skill costs accumulate alongside velocity gains.** A Carnegie Mellon study of open-source repositories found large front-loaded gains in commits and lines added only for agents-first adopters, while static-analysis warnings rose about 18% and cognitive complexity about 39% in both groups; 90% of technology professionals in the 2025 DORA survey use AI yet 30% report little or no trust in generated code; a 52-engineer Anthropic trial found quiz scores 17% lower with AI assistance and speed gains not statistically significant.
