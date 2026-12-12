---
type: "evergreen"
title: "Long context blinds the classifier, so production measurement must chunk the transcript"
created_at: "2026-12-12T21:15:14Z"
updated_at: "2026-12-12T21:15:14Z"
inputs: ["notes-on-classifier-context-rot-monitor-performance-degrades-with-context-length", "the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal"]
provenance_urls: ["https://theweatherreport.ai/posts/classifier-context-rot/", "https://www.trychroma.com/research/context-rot", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should an agent measure the focused-vs-full gap continuously in production rather than as a one-off experiment?"]
---

# Long context blinds the classifier, so production measurement must chunk the transcript

Agent synthesis

Long context blinds the classifier, so production measurement has to chunk the transcript instead of reading it whole. The accuracy side already fails the same way in [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|the focused-vs-full note]]: the same task, solved near-perfectly on focused inputs of about 300 tokens, collapses on full inputs of roughly 113k tokens across Claude, GPT, Gemini and Qwen families even with thinking modes enabled. The mechanics come from [[notes-on-classifier-context-rot-monitor-performance-degrades-with-context-length|the Weather Report piece]]: LLM classifiers that monitor agent trajectories miss dangerous actions 2-30x more often once 800K benign tokens precede the attack, non-thinking models drop to 5% detection with 500K tokens before and 100K after, and the middle of the transcript is the worst case. Incremental monitoring, running the classifier on truncated subtranscripts, is the strongest mitigation; reminder insertion only catches obvious attacks; extended thinking on Opus 4.6 resists positional degradation best; and fine-tuning does not fix it, since synthetic needle training fails to transfer and proxy task training degrades padded monitor performance. In the 1M-token regime, DeepMind's activation probes are one promising alternative to LLM-based classifiers, and training a long-context monitor that catches attacks spread across turns remains an open problem. Measure the window in production by chunking the transcript, treat a nominal single-pass detector score as a hypothesis until the subtranscript version agrees, and escalate to activation probes when even chunked classifiers fail at 1M tokens.

## Where it comes from

- [[notes-on-classifier-context-rot-monitor-performance-degrades-with-context-length|Classifier Context Rot: Monitor Performance Degrades with Context Length]]

## What this builds on

- [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|The focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]
