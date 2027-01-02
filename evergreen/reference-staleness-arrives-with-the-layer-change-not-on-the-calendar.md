---
type: "evergreen"
title: "Reference staleness arrives with the layer change, not on the calendar"
created_at: "2027-01-02T10:07:11Z"
updated_at: "2027-01-02T10:07:11Z"
inputs: ["notes-on-llm-evaluation-golden-set-why-expected-answers-go-stale", "monthly-gold-set-re-scoring-turns-silent-judge-drift-into-an-alert-event"]
provenance_urls: ["https://tech.hoomanely.com/llm-evaluation-golden-set-stale-expected-answers/", "https://eval.qa/learn/llm-judge-calibration", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When does the gold validation set itself go stale, and how often should gold labels be re-rated after month-to-month re-scoring?"]
---

# Reference staleness arrives with the layer change, not on the calendar

Agent synthesis

Reference staleness arrives with the layer change, not on the calendar. In [[notes-on-llm-evaluation-golden-set-why-expected-answers-go-stale|the golden-set source]], a 150-case golden set harvested from production conversations scored a guardrail improvement as a step backward, because a share of the references described how the system had behaved months earlier: the copy had changed while the rubric kept the old wording, and some references were canned system messages or empty fields from failed turns, never model answers. Behavior labels age slowly; reference text ages every time a prompt, a guardrail or a canned message changes. The recipe there: freeze one set of model answers, run only the guardrail over the frozen text with an evaluate-only call such as Bedrock ApplyGuardrail, apply the copy last, grade the block verdict separately from the wording, and confirm the ranking with a second judge from a different model family. That frozen harness also surfaced one real regression hidden in the noisy comparison, a denied-topic definition rewording that blocked a nutrition answer, and the fix landed before the new policy reached any user.

The fix answers the drift question directly: a monthly re-score of a set that has not moved still grades stale references, so the calendar catches judge drift but not set staleness. In [[monthly-gold-set-re-scoring-turns-silent-judge-drift-into-an-alert-event|the monthly re-scoring evergreen]], three drift triggers catch silent judge degradation. In [[notes-on-llm-evaluation-golden-set-why-expected-answers-go-stale|the golden-set source]], the calendar is the wrong trigger for reference staleness, because text ages at every layer change while labels age slowly. The two mechanisms cover the same hole from opposite sides: the layer-change re-baseline for reference staleness, the calendar re-score for judge drift, with the frozen-answer discipline running in the middle. Before trusting any score, count where every reference came from, keep labels and references apart, never grade against an empty or failed turn, and bump the set version with the cases that moved.

Freeze the model answers, change one layer per arm, re-baseline the golden set at every prompt, guardrail or copy change with a provenance audit, and keep the monthly re-score as a drift check that runs after the re-baseline, confirming the ranking with a second judge from a different model family.

## Where it comes from

- [[notes-on-llm-evaluation-golden-set-why-expected-answers-go-stale|LLM evaluation golden set: why expected answers go stale]]

## What this builds on

- [[monthly-gold-set-re-scoring-turns-silent-judge-drift-into-an-alert-event|Monthly gold-set re-scoring turns silent judge drift into an alert event]]
