---
title: "length-controlled pairs"
---

Length-controlled pairs are a judge-audit technique that truncate or pad responses to equal token counts and measure the flip rate, with >10% indicating a meaningful length confound.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|Judge bias audits convert a biased oracle into a calibrated instrument]] — "length-controlled pairs, position-swapped controls, and format-stripped comparisons"
- [[Source Notes/notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Notes on: Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]] — "Length-controlled pairs truncate or pad responses to equal token counts and measure the flip rate (>10% is a meaningful confound)"

## Relations

- part of [[Entities/Concept/three-audits|three audits]] — "Three audits expose the bias floor in an afternoon. Length-controlled pairs truncate or pad responses to equal token counts and measure the flip rate (>10% is a meaningful confound); position-swapped controls discard verdicts that flip between orderings (roughly doubling judge cost); format-stripped comparisons normalize out headings, bullets, bold, and tables and measure the score delta from presentation." ([[Source Notes/notes-on-your-llm-judge-has-a-length-bias-a-position-bias-and-a-format-bias-and-nobody-is-auditing|Notes on: Your LLM Judge Has a Length Bias, a Position Bias, and a Format Bias — and Nobody Is Auditing Yours - TianPan.co]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
