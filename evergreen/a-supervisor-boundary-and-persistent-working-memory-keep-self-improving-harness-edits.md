---
type: "evergreen"
title: "A supervisor boundary and persistent working memory keep self-improving harness edits compounding"
created_at: "2027-01-01T13:04:10Z"
updated_at: "2027-01-01T13:04:10Z"
inputs: ["notes-on-what-1-000-harness-experiments-taught-me-about-self-improving-agents", "clustered-failure-mechanisms-not-one-shot-wins-drive-harness-self-edits"]
provenance_urls: ["https://www.henrypan.com/blog/2026-05-25-self-improvement-harness/", "https://arxiv.org/html/2606.09498v1", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How do clustered failure mechanisms in a self-editing harness interact with the non-regression gate once the harness has sequential tasks with recurrent evidence?"]
---

# A supervisor boundary and persistent working memory keep self-improving harness edits compounding

Agent synthesis

A supervisor boundary and persistent working memory turn harness self-improvement into a compounding experiment system. The Improvement Agent never edits the harness directly: a deterministic supervisor syncs the change, validates the patch, freezes the experiment contract, and only then launches the run, so each experiment tests one mechanism at a time under a frozen panel and budget (see: [[clustered-failure-mechanisms-not-one-shot-wins-drive-harness-self-edits|the clustered-failure note]]). In [[notes-on-what-1-000-harness-experiments-taught-me-about-self-improving-agents|the new source]], the promotion gate compares each task against a baseline solve rate pooled from the active baseline and the 20 most recent eligible candidates, excludes trials where the candidate's own rule fired, vetoes any significant regression first, and then checks for improvement: 217 single-trial candidates died on regression in one streak, and the pooled gate caught cases the aggregate hides.

Persistence carries evidence across runs. The file experiments/learning.md records the current bottleneck, exhausted mechanisms, and research leads, so the next experiment starts from prior findings instead of a blank slate: after a regressed probe, the agent wrote 'do not relaunch with other variants of the gate without a new mechanism axis first' into learning.md, and the follow-up experiments each picked a different axis. The mechanism then compounded: an exp-020 late-budget trigger plus a verify-count gate plus an output-side reasoning downgrade moved large-scale-text-editing from 1/6 to 3/3, and the downgrade applied inside the trial rather than globally.

The boundary also keeps the edit surface legible. The editable surface is config/harness_config.json, src/harness/core.py, and tests/test_core.py, with a launch gate that rejects any candidate touching other files or mutating fields outside focus_name: the supervisor stopped 15 of 1,211 loops for protocol violations and corrected 13 of 1,119 post-run attempts, the machine-enforced counterpart to the prompt instructions that failed the opening 2.5-hour run (task-specific hints and reasoning-budget inflation). A single core.py still grew to 104 top-level definitions and 2,783 LOC, so the loop compounds only when the contract stays frozen, the memory stays explicit, and the gate stays asymmetric.

## Where it comes from

- [[notes-on-what-1-000-harness-experiments-taught-me-about-self-improving-agents|What 1,000+ Harness Experiments Taught Me About Self-Improving Agents]]

## What this builds on

- [[clustered-failure-mechanisms-not-one-shot-wins-drive-harness-self-edits|Clustered failure mechanisms, not one-shot wins, drive harness self-edits]]
