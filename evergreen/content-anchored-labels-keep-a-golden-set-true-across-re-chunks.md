---
type: "evergreen"
title: "Content-anchored labels keep a golden set true across re-chunks"
created_at: "2026-12-16T07:11:27Z"
updated_at: "2026-12-16T07:11:27Z"
inputs: ["notes-on-github-aton-of-data-retrieval-eval-every-re-chunk-quietly-invalidates-part-of-your-rag", "a-frozen-eval-is-only-valid-against-the-index-it-was-written-against"]
provenance_urls: ["https://github.com/aton-of-data/retrieval-eval", "https://tianpan.co/blog/2026/05/07/rag-eval-invalidation-corpus-update-paradox", "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do teams keep a frozen eval valid when the corpus itself is updated, and what should the anchor check catch before a release fires?"]
---

# Content-anchored labels keep a golden set true across re-chunks

Agent synthesis

A re-chunk silently invalidates a golden set. Labels stored as chunk IDs keep pointing at positions that no longer exist, while the metrics keep computing against ground truth that is partly gone. In this failure the eval is not measuring the model, it is measuring the gap between the old map and the new one.

According to [[notes-on-github-aton-of-data-retrieval-eval-every-re-chunk-quietly-invalidates-part-of-your-rag|the retrieval-eval source]], every chunk can carry an identity derived from content instead of position (sha256 of the document URI, revision, ordinal, normalized text, and chunker fingerprint), so a label points at the text a human actually read. The drift command then classifies every label as VALID, RE_ANCHORABLE, MERGED, SPLIT, or ORPHANED, and in the source's worked example 312 judgments labeled against recursive/512 now sit against recursive/384, with 40% no longer matching the live corpus (47 RE_ANCHORABLE, 24 MERGED, 34 SPLIT, 19 ORPHANED). The two recoverable classes re-anchor in place, 71 labels in the example, while the rest go to a human, because guessing at SPLIT or ORPHANED text would fabricate ground truth. Drift exits non-zero on decay and runs in CI before scoring; a failure ratio above 0.1 raises an error that says the golden set has decayed.

This is the concrete instrument for the gap [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|the frozen-eval note]] leaves open: a freeze of the tasks and the judge that leaves the index unfrozen, so the freeze can lie. The content-anchored label closes exactly that gap, because the label remembers what it measured regardless of where the chunk sits, and drift catches the index move the same way a pre-registered re-test treats every release.

Pre-register the freeze against the substrate, not just the model. The chunker, index version, and eval set version together, run drift in CI before score, re-anchor what is recoverable, route the rest to humans, and gate on worst-stratum recall so an average cannot hide a broken query class.

## Where it comes from

- [[notes-on-github-aton-of-data-retrieval-eval-every-re-chunk-quietly-invalidates-part-of-your-rag|GitHub - aton-of-data/retrieval-eval: Every re-chunk quietly invalidates part of your RAG test suite. retrieval-eval tells you which labels are still true, and repairs the ones it can.]]

## What this builds on

- [[a-frozen-eval-is-only-valid-against-the-index-it-was-written-against|A frozen eval is only valid against the index it was written against]]
