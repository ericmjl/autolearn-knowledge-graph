---
type: "evergreen"
title: "Vary the wrapper, not the task, to audit format sensitivity"
created_at: "2026-12-20T03:12:07Z"
updated_at: "2026-12-20T03:12:07Z"
inputs: ["notes-on-gorilla-large-language-model-connected-with-massive-apis", "when-a-stress-test-gain-evaporates-the-gain-lives-in-the-protocol"]
provenance_urls: ["https://gorilla.cs.berkeley.edu/blogs/17_bfcl_v4_prompt_variation.html", "https://arxiv.org/html/2507.05619v2", "https://arxiv.org/abs/2609.18366", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How does format-driven sensitivity in eval scorers differ from content-driven sensitivity, and how do you audit for it?"]
---

# Vary the wrapper, not the task, to audit format sensitivity

Agent synthesis

Format sensitivity is auditable by varying the wrapper, not by trusting the score: freeze the task, change one envelope each time, and track which dimension carries the score. According to [[notes-on-gorilla-large-language-model-connected-with-massive-apis|the BFCL V4 source]], a model should produce the correct output for a given query regardless of variations in input format, so the audit holds task semantics fixed and perturbs only the envelope. The audit varies five dimensions, return format (Python, JSON, verbose XML, concise XML), function documentation format (JSON, Python, XML), tool call tag presence, prompt format (plaintext vs Markdown) and prompt style (classic vs experimental), across 26 prompt variations and 200 single-turn entries drawn from 2351, with the 200-entry subset verified to track full-set performance linearly across 39 evaluated models.

The mechanism separates format-driven sensitivity from content-driven sensitivity. A format-driven gain is one that survives the protocol only under a specific wrapper: According to [[notes-on-gorilla-large-language-model-connected-with-massive-apis|the BFCL V4 source]], performance drops concentrate on XML return formats even for large models like watt-tool-70B and claude-3.7-sonnet, and JSON function documentation beats XML and Python (lowest), while prompt format and paraphrase produce no consistent effect. Tool-use-trained models fail hardest: watt-tool-70B will not emit JSON format calls and CoALM-70B drops near zero under tool call tag requirements, and small models (Llama-3.1-8B-Instruct, BitAgent-8B) degrade sharply under tags.

This is the same act as the protocol stress tests in [[when-a-stress-test-gain-evaporates-the-gain-lives-in-the-protocol|the loss note]]: perturb the graded protocol while holding task semantics fixed, then separate format-driven sensitivity from content sensitivity and report the retained gain. A single-format benchmark hides exactly the wrapper sensitivity that a protocol audit exposes: a gain credited by an in-loop score and a flat held-out result still owes one format round before it can be trusted.

Adopt the BFCL V4 sweep as the standing audit: run the return format, function documentation format, and tag variation on the eval set, tabulate which dimension carries the score, and report the sensitivity surface alongside the headline number. A score measured under one wrapper is an estimate with untested sensitivity, not a verdict.

## Where it comes from

- [[notes-on-gorilla-large-language-model-connected-with-massive-apis|🦍 Gorilla: Large Language Model Connected with Massive APIs]]

## What this builds on

- [[when-a-stress-test-gain-evaporates-the-gain-lives-in-the-protocol|When a stress-test gain evaporates, the gain lives in the protocol]]
