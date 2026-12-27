---
type: "evergreen"
title: "A three-way uncertain verdict routes the flagged tail and re-derives as traffic drifts"
created_at: "2026-12-27T15:11:59Z"
updated_at: "2026-12-27T15:11:59Z"
inputs: ["notes-on-how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide", "human-review-routes-the-flagged-tail-not-every-output"]
provenance_urls: ["https://dev.to/anis_meziani_52aab42304a8/how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide-k7i", "https://alpeshnakrani.com/blog/human-in-the-loop-evaluation/", "https://www.fiddler.ai/blog/human-in-the-loop-evaluation-llm-apps", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you set and re-derive human-review flagged-tail routing thresholds as traffic, model updates, and adversaries change?"]
---

# A three-way uncertain verdict routes the flagged tail and re-derives as traffic drifts

Agent synthesis

Closed-set decisions route on a three-way verdict, not a forced answer. In [[notes-on-how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide|the Jev source]], the workflow returns a probability for each option in one pass and maps the outcome into yes (0.7 or above), no (0.3 or below), or uncertain, with the uncertain band wired to a review queue before going live; a run with no uncertain route fails loudly with the best guess and its confidence instead of silently picking a label. The threshold starts at 0.7 and is a hypothesis, not a truth: an independent study measured the model's calibration error at 0.107 on out-of-distribution support tickets.

According to [[human-review-routes-the-flagged-tail-not-every-output|the flagged-tail evergreen]], human review scales by routing the flagged tail, not every output. What [[notes-on-how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide|the Jev source]] adds is the mechanics that keep that route honest. The uncertain share is the first signal to move when traffic or a description drifts: a wave of documents sitting just below the threshold points to a description to rewrite or a threshold to revisit, not a model to change. The best guess rides in the run trace for the reviewer, never presented as a decision, and routing is priced as cost per completed document, model cost plus human time, not per call. That framing beats the alternative too: the old flow paid a generation loop per email and per unsettled line, parsed answers outside the list, and carried no usable confidence.

The verdict is a standing measurement problem, not a launch setting. Label a sample by hand first, measure accuracy above the threshold rather than only overall, and re-check the uncertain share on every drift alarm; a rising share with scores clustered just below the gate means rewrite the description or revisit the gate, not retrain the model. The honest limit is that the threshold itself is still unsettled: per-workflow, per-route, or learned-from-corrections all remain open, and no one can tell yet which one wins.

## Where it comes from

- [[notes-on-how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide|How we made an AI workflow 100x cheaper and 27% faster: we stopped asking an LLM to decide]]

## What this builds on

- [[human-review-routes-the-flagged-tail-not-every-output|Human review routes the flagged tail, not every output]]
