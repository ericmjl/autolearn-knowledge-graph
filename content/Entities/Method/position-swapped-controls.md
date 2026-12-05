---
title: "position-swapped controls"
---

Position-swapped controls are an audit technique that discards judge verdicts that flip between orderings, at roughly double the judge cost.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Notes on: Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]] — "position-swapped controls discard verdicts that flip between orderings (roughly doubling judge cost)"

## Relations

- part of [[Entities/Concept/three-audits|three audits]] — "Three audits expose the bias floor in an afternoon. Length-controlled pairs truncate or pad responses to equal token counts and measure the flip rate (>10% is a meaningful confound); position-swapped controls discard verdicts that flip between orderings (roughly doubling judge cost); format-stripped comparisons normalize out headings, bullets, bold, and tables and measure the score delta from presentation." ([[Source Notes/notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Notes on: Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
