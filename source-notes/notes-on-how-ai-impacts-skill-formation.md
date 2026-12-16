---
type: "source-note"
title: "Notes on: How AI Impacts Skill Formation"
raw: "how-ai-impacts-skill-formation"
url: "https://arxiv.org/html/2601.20245v2"
created_at: "2026-12-16T09:02:26Z"
updated_at: "2026-12-16T09:02:26Z"
---

# Notes on: How AI Impacts Skill Formation

- Source: [[how-ai-impacts-skill-formation]]
- Link: <https://arxiv.org/html/2601.20245v2>

## What it says

Anthropic Safety Fellows randomized experiment with 52 developers learning a new Python library (Trio), asking whether AI assistance improves productivity or impairs skill formation. AI use lowered the quiz score by 17% (Cohen's d=0.738, p=0.010, four-point gap on a 27-point quiz) with no statistically significant productivity gain on average. Qualitative analysis of screen recordings found six interaction patterns; high-scoring patterns (65%-86% quiz) used AI for conceptual queries and explanations, while low-scoring patterns (24%-39%) delegated all code generation. AI users saw fewer errors (median 1 vs 3), which the authors attribute to the control group's error-driven learning. Learning modes in assistants (ChatGPT Study Mode, Claude Code Explanatory) are suggested as interventions. The authors also note the study is a one-hour snapshot with no longitudinal follow-up.

## Claims drawn from this source

- **AI assistance reduces skill formation on a new library.** The AI treatment group scored significantly lower on the skill quiz (4.15-point gap on 27 points, 17%, Cohen's d=0.738, p=0.010), and the effect holds controlling for warm-up task time (d=0.725, p=0.016).
- **No net productivity gain from AI on a new-skill task.** Average completion time did not improve significantly (median 19 minutes AI vs 23 minutes control); the lack of gain came from time spent composing AI queries (some participants spent up to 11 minutes on queries and up to 15 questions).
- **Debugging scores show the largest treatment-control gap.** The largest score gap between AI and control groups was on debugging questions and the smallest on code reading, because control-group participants encountered and independently resolved more errors.
- **Six interaction patterns divide into two outcome clusters.** Low-scoring patterns (AI Delegation, Progressive AI Reliance, Iterative AI Debugging; 24%-39% quiz) involve heavy AI reliance and fewer errors; high-scoring patterns (Conceptual Inquiry, Hybrid Code-Explanation, Generation-Then-Comprehension; 65%-86% quiz) involve more cognitive effort and independent thinking.
- **Control-group participants encountered more errors.** The median AI participant encountered only one error in the entire task and only two of 12 error-free completers were in the control group; encountering and independently resolving errors, especially Trio-related errors, drives learning.
- **AI assistance reduces active coding time.** In the AI condition, time shifted from actual coding to interacting with the assistant and reading/understanding its output.
- **Learning modes are a proposed mitigation (assistant-side).** The authors point to learning modes such as ChatGPT Study Mode and Claude Code Explanatory mode as ways AI can assist exerting cognitive effort.
- **The study is a one-hour snapshot with no longitudinal follow-up.** Skill formation was measured over a one-hour task on a single library, not across months or years; agentic tools would likely widen the gap, and no real-world longitudinal measurement of AI adoption and skill development is reported.
