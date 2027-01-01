---
type: "evergreen"
title: "Two-tier rotation, not the detection layer, keeps a private benchmark's scores honest"
created_at: "2027-01-01T14:03:59Z"
updated_at: "2027-01-01T14:03:59Z"
inputs: ["notes-on-private-benchmark-contamination-rotation-and-holdout-hygiene-for-ai-labs", "content-level-overlap-not-substring-matching-certifies-a-rewritten-benchmark-prompt"]
provenance_urls: ["https://auraone.ai/resources/blog/private-benchmark-contamination-rotation-and-holdout-hygiene", "https://mbrenndoerfer.com/writing/benchmark-contamination-llm-detection-mitigation", "https://nexbytelab.com/ngram-dedup-paraphrase-benchmark-leak-detection/", "https://arxiv.org/abs/2607.20911", "https://arxiv.org/html/2606.12344v2", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do teams decide whether a rewritten benchmark prompt is contaminated when the split-gap check is unavailable because private-split data stays private?"]
---

# Two-tier rotation, not the detection layer, keeps a private benchmark's scores honest

Agent synthesis

A private benchmark's checkpoint scores stay honest only when held-out items are segregated at creation time and maintained as a locked confidential anchor slice paired with rotating fresh slices. The detection layer flags item-level contamination risk. It never proves training-data exposure.

According to [[notes-on-private-benchmark-contamination-rotation-and-holdout-hygiene-for-ai-labs|the AuraOne rotation source]], every item gets tagged train, calibration, or held_out_eval before delivery, and no pipeline may export held_out_eval items into SFT, RLHF, or RL training bundles. Unique non-semantic canary identifiers and SHA-256 prompt or item hashes let automated audits catch accidental repository or dataset leakage quickly. That segregation replaces the split-gap check when private-split data stays private: a checkpoint that surges on the older anchor items while staying flat on freshly authored unseen tasks leaks or overfits prompts rather than generalizes.

The detection layer adds a second layer, not a certificate. contamination-audit scans evaluation JSONL items for n-gram overlap, canary hits, exact hashes, and answer-pattern matches, with optional embedding similarity when a configured endpoint is available, and reports item-level findings. According to [[content-level-overlap-not-substring-matching-certifies-a-rewritten-benchmark-prompt|the content-level overlap evergreen]], a rewrite slips through each surface layer only where it shares no structure at all, which is exactly the case where item-level audit and the anchor/fresh asymmetry together catch what a per-example check cannot. A Regression Bank complements the suite: previously fixed production failures must not return, the blind held-out suite tests unseen generalization, and neither should leak into training splits.

Tag every item before delivery, keep the anchor slice blind and never share it with prompt engineers or data authors, rotate the fresh slice on a fixed protocol, and treat every detection finding as a review trigger rather than a verdict. The anchor-versus-fresh split, not the detection score, is the instrument that tells a leaking checkpoint from a generalizing one.

## Where it comes from

- [[notes-on-private-benchmark-contamination-rotation-and-holdout-hygiene-for-ai-labs|Private Benchmark Contamination, Rotation, and Holdout Hygiene for AI Labs]]

## What this builds on

- [[content-level-overlap-not-substring-matching-certifies-a-rewritten-benchmark-prompt|Content-level overlap, not substring matching, certifies a rewritten benchmark prompt]]
