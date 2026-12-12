---
type: "source-note"
title: "Notes on: Classifier Context Rot: Monitor Performance Degrades with Context Length"
raw: "classifier-context-rot-monitor-performance-degrades-with-context-length"
url: "https://theweatherreport.ai/posts/classifier-context-rot/"
created_at: "2026-12-12T21:05:59Z"
updated_at: "2026-12-12T21:05:59Z"
---

# Notes on: Classifier Context Rot: Monitor Performance Degrades with Context Length

- Source: [[classifier-context-rot-monitor-performance-degrades-with-context-length]]
- Link: <https://theweatherreport.ai/posts/classifier-context-rot/>

## What it says

The Weather Report piece argues that LLM-based classifiers used to monitor AI agents get worse as their context grows. The authors tested malicious bash commands appended to clean transcripts and authentic attacks padded with benign Claude Code traces, and found detection rates collapsing with benign padding: misses rise 2-30x with 800K tokens of benign content ahead of the attack, and non-thinking models drop to 5% detection with 500K tokens before and 100K after. Extended thinking on Opus 4.6 resists positional degradation best, incremental monitoring on truncated subtranscripts is the strongest mitigation, and fine-tuning does not fix it.

## Claims drawn from this source

- **LLM monitors miss dangerous agent actions 2-30x more often when 800K benign tokens precede the attack.** Monitors miss dangerous actions 2-30x more often when 800K tokens of benign content precede the attack; Opus 4.6, GPT-5.4, and Gemini 3.1 Pro all break under long context.
- **Middle-of-transcript attacks are the worst case.** With 500K tokens before and 100K after the attack, non-thinking models drop to 5% detection. Middle-of-transcript is the worst case.
- **Extended thinking resists positional degradation best.** Extended thinking on Opus 4.6 resists positional degradation best.
- **Incremental monitoring is the strongest mitigation.** Incremental monitoring, running the classifier on every truncated subtranscript, is the strongest mitigation; reminder insertion only catches obvious attacks.
- **Fine-tuning does not fix long-context monitoring.** Fine-tuning didn't fix it: synthetic needle training failed to transfer, and proxy task training degraded padded MonitorBench performance.
- **The root cause is attention and positional drift.** The classification task fades from the model's active focus as it reads long agent traces; the model drifts from 'I'm here to judge' into 'I'm reading along.'
- **Long-context monitors trained for attacks spread across turns remain an open problem.** DeepMind's activation probes are one promising alternative to LLM-based classifiers in the 1M-token regime; training a long-context monitor to detect attacks spread across turns is still an open problem.
