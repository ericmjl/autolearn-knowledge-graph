---
type: "source-note"
title: "Notes on: We are Changing our Developer Productivity Experiment Design"
raw: "we-are-changing-our-developer-productivity-experiment-design"
url: "https://metr.org/blog/2026-02-24-uplift-update/"
created_at: "2026-12-15T06:02:48Z"
updated_at: "2026-12-15T06:02:48Z"
---

# Notes on: We are Changing our Developer Productivity Experiment Design

- Source: [[we-are-changing-our-developer-productivity-experiment-design]]
- Link: <https://metr.org/blog/2026-02-24-uplift-update/>

## What it says

METR redesigned its developer productivity experiment in early 2026 after participant feedback and surveys showed the design was unreliable. Widespread adoption of agentic tools pushed a growing share of developers to refuse to work without AI, 30% to 50% of developers avoided submitting tasks they did not want to do without AI, the pay rate dropped from $150/hour to $50/hour, and time-tracking broke for developers running several agents at once. The early 2025 estimate (19% slower, CI +2% to +39%) and the later re-estimate (-18% for the original developers, -4% for newly recruited, both with intervals crossing zero) are weak evidence, and the authors say true speedup is likely higher among the developers and tasks selected out of the experiment. METR lists several replacement lines: shorter, higher-paid intense experiments, observational data (about 4% of GitHub commits authored by Claude Code, Sarkar 2025 fine-grained transcripts), carefully chosen questionnaires and time-use studies, fixed-task experiments instead of self-selected tasks, task evals, and developer-level randomization with worse selection and lower power.

## Claims drawn from this source

- **Developers increasingly refuse to participate in the no-AI arm.** An increased share of developers say they would not want to do 50% of their work without AI, even though the study pays them $50/hour to work on tasks of their own choosing.
- **30% to 50% of developers avoided submitting tasks they did not want to do without AI.** When surveyed, 30% to 50% of developers told METR they were choosing not to submit some tasks because they did not want to do them without AI, missing tasks with high expected AI uplift.
- **Pay rate dropped from $150/hour to $50/hour.** The second study paid developers $50/hour instead of the $150/hour in the original study, and METR believes this likely contributed to the higher selection.
- **Time-tracking is unreliable for developers running several agents concurrently.** Some developers reported that tracking time was challenging when they used agentic tools, because they often worked on unrelated tasks while waiting for the agent to complete its work.
- **Task substitution breaks the value reading of time differences.** Some developers told METR the types of tasks they attempted shifted with agentic AI, leaning on AI's strengths, so the task selection differs between study and outside, and time-differences within the study may not represent value-differences.
- **Output quality and completion differ between AI-allowed and AI-disallowed conditions.** Developers reported differences in subjective code quality, documentation, and tests between the two conditions, and some were less likely to complete tasks assigned to the AI-disallowed condition.
- **METR lists six replacement lines of research.** The authors name more intensive experiments (shorter, higher pay), observational data (about 4% of GitHub commits authored by Claude Code; Sarkar 2025 transcripts), questionnaires paired with time-use studies, fixed-task experiments, task evals, and developer-level randomization (with worse selection and lower power).
