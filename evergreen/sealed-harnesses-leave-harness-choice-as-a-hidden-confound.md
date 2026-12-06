---
type: "evergreen"
title: "Sealed harnesses leave harness choice as a hidden confound"
created_at: "2026-12-06T14:09:15Z"
updated_at: "2026-12-06T14:09:15Z"
inputs: ["notes-on-harness-affects-cost-more-than-correctness", "transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval"]
provenance_urls: ["https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do sealed harnesses hold when agents have tool access at scoring time, such as web search or MCP servers?"]
---

# Sealed harnesses leave harness choice as a hidden confound

Agent synthesis

Sealed harnesses isolate the answer channel, but harness choice still hides a confound underneath the score: the same model moves through harnesses that cost up to five times more while success rates barely move.

The mechanism is a split measurement. A sealed harness removes the leakage channels the transcript auditor cannot see, deleting .git history before the agent starts, reinitializing the repository as a fresh single-commit repo, and denying network access through an allow-listed proxy. That is what makes the standard-versus-strict gap read as coding ability rather than answer lookup. The other half of the picture, according to [[notes-on-harness-affects-cost-more-than-correctness|the HarnessTax study]], comes from 21 model-harness pairs across SWE-bench Lite and Terminal-Bench 2.0: Claude Fable 5 moved from 96.7% to 97.8% across Pi, Codex, and Claude Code, while Claude Code cost about 2.0x Pi and 1.6x Codex on SWE-bench Lite. The average harness effect on success rate stays within ±2% on SWE-bench Lite and ±5% on Terminal-Bench 2.0, and the cost gap runs wider still: Claude Code means over ten times Pi's initial context per model, so the harness tax begins with the first model call.

The evidence cuts in both directions. Sealing history and egress keeps the agent from fetching the fix, the same leakage that made 57% of successful Opus 4.8 Max resolutions read as answer retrieval rather than capability in [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|the Cursor study]], and HarnessTax confirms that the sealed number remains a number about a model-plus-harness pair. Models also perform better outside their provider's harness: an alternative harness won nine of twelve comparisons across six Anthropic and OpenAI models, and the winning setup often costs markedly less. A provider-pinned default therefore spreads a hidden cost across every score that reports the model alone.

Sealed harnesses turn the audit into a model claim, but they leave the harness-cost confound sitting underneath everything they certify (see: [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|transcript audits and sealed harnesses separate capability from answer retrieval]]).

Pin one harness before scoring, report the harness next to the model name, and budget for the harness with the same rigor as the model, so the standard and strict numbers read against one named configuration.

## Where it comes from

- [[notes-on-harness-affects-cost-more-than-correctness|Harness affects cost more than correctness]]

## What this builds on

- [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|Transcript audits and sealed harnesses separate capability from answer retrieval]]
