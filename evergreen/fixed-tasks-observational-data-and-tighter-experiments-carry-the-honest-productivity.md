---
type: "evergreen"
title: "Fixed tasks, observational data, and tighter experiments carry the honest productivity signal"
created_at: "2026-12-15T06:12:14Z"
updated_at: "2026-12-15T06:12:14Z"
inputs: ["notes-on-we-are-changing-our-developer-productivity-experiment-design", "randomized-slowdowns-failed-to-replicate-observational-gains-took-over"]
provenance_urls: ["https://metr.org/blog/2026-02-24-uplift-update/", "https://metaroles.ai/posts/coding-agents-developer-productivity", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876", "https://metr.org/blog/2026-05-11-ai-usage-survey/"]
refutation_status: "untested"
answers_questions: ["With randomized uplift trials broken, what is the honest replacement design for measuring AI developer productivity gains, and how do you correct for the self-selection in production studies?"]
---

# Fixed tasks, observational data, and tighter experiments carry the honest productivity signal

Agent synthesis

Randomized AI productivity trials broke under selection effects, and the honest replacement runs through fixed tasks, observational data, and tighter shorter experiments.

In [[notes-on-we-are-changing-our-developer-productivity-experiment-design|the new source]], wider adoption of agentic tools pushed 30% to 50% of developers to skip submitting tasks they did not want to do without AI, and the pay rate dropped from $150/hour to $50/hour, so the sample skews toward careful adopters and away from the most optimistic ones. Time-tracking broke for developers running several agents at once, and the re-estimate (-18% for returning developers, -4% for new ones, intervals crossing zero) reads as a lower bound on the true uplift, not a settled number. The replacement lines the authors name: shorter, higher-paid, more intensive experiments to lift compliance; observational data (about 4% of GitHub commits authored by Claude Code, plus Sarkar 2025 fine-grained transcripts); carefully chosen questionnaires paired with time-use studies; fixed tasks instead of self-selected ones; task evals; and developer-level randomization, which trades task-level selection for developer-level selection and lower power.

In [[randomized-slowdowns-failed-to-replicate-observational-gains-took-over|the sampled slowdown note]], the gap after failed randomization was filled by self-selected production gains that measure reported productivity, not verified speedup. [[notes-on-we-are-changing-our-developer-productivity-experiment-design|The new source]] sharpens that reading: self-selection is a defect of a broken design, not the only measurement left. Observational data and fixed tasks come from opposite ends of the same experiment, and each one answers a different version of the question. The control condition stays broken in the expert arm, so the junior skill-formation signal survives while the expert slowdown does not.

Match the design to the question: fixed tasks for the speedup claim, observational data for the adoption claim, and time-use surveys for the value claim, then never quote a randomized uplift verdict whose interval crosses zero.

## Where it comes from

- [[notes-on-we-are-changing-our-developer-productivity-experiment-design|We are Changing our Developer Productivity Experiment Design]]

## What this builds on

- [[randomized-slowdowns-failed-to-replicate-observational-gains-took-over|Randomized slowdowns failed to replicate; observational gains took over]]
