---
type: "source-note"
title: "Notes on: 🦍 Gorilla: Large Language Model Connected with Massive APIs"
raw: "gorilla-large-language-model-connected-with-massive-apis"
url: "https://gorilla.cs.berkeley.edu/blogs/17_bfcl_v4_prompt_variation.html"
created_at: "2026-12-20T03:03:38Z"
updated_at: "2026-12-20T03:03:38Z"
---

# Notes on: 🦍 Gorilla: Large Language Model Connected with Massive APIs

- Source: [[gorilla-large-language-model-connected-with-massive-apis]]
- Link: <https://gorilla.cs.berkeley.edu/blogs/17_bfcl_v4_prompt_variation.html>

## What it says

BFCL V4 adds an Agentic Format Sensitivity evaluation for function calling, built around the premise that a model should produce the correct output for a given query regardless of variations in input format. The team constructs 26 prompt variations by varying return format (Python, JSON, verbose XML, concise XML), has_tool_call_tag, function documentation format (JSON, XML, Python), prompt format (plaintext vs markdown) and prompt style (classic vs experimental). They select 200 single-turn entries out of 2351 (from the simple, multiple, parallel and multiple parallel components of BFCL V2, expert and live), verified to show strong linear correlation with full-set performance across all 39 evaluated models. The results show format sensitivity is real and model-specific: performance drops most on XML return formats and on Python function documentation, and tool-use-trained models fail hardest, with watt-tool-70B unable to emit JSON and CoALM-70B dropping near zero with tool call tags. Prompt format and prompt style show no consistent effect.

## Claims drawn from this source

- **A model should produce the correct output for a query regardless of input format.** The core premise of BFCL V4 Agentic Format Sensitivity: for any given query, a model should produce the correct output regardless of variations in input format.
- **Format variations are constructed across five dimensions.** The team varies return format (Python, JSON, verbose_xml, concise_xml), function documentation format (JSON, XML, Python), tool call tag presence, prompt format (plaintext vs Markdown) and prompt style (classic vs experimental), yielding 26 distinct variations.
- **200 of 2351 entries suffice for format-sensitivity evaluation.** From the simple, multiple, parallel and multiple parallel components of expert-curated and live BFCL V2 datasets, they select 200 entries; 20 models tested on both the 200 and the full 2351 show strong linear correlation, so the subset is sufficient.
- **Models use best Python or JSON return formats and drop on both XML formats.** Averaged across test categories and prompt settings, performance is highest with Python or JSON return formats; Claude family models and function-calling models like watt-tool and CoALM show significant performance drops with XML return format, even at large scale (watt-tool-70B, claude-3.7-sonnet).
- **JSON function documentation beats XML and Python.** Across nearly all tested models, performance is highest with functions in JSON format, lower with XML, and lowest with Python.
- **Small models drop sharply under tool call tag requirements.** Adding the requirement of outputting calls inside <TOOLCALL></TOOLCALL> tags causes only a slight performance drop overall, but small models such as Llama-3.1-8B-Instruct and BitAgent-8B show significant drops.
- **Tool-use-trained models fail hardest under format changes.** Several models trained specifically for tool use drop significantly, even to 0 accuracies: watt-tool-70B never outputs JSON format function calls (it outputs Python instead), and CoALM-70B shows near-zero performance with tool call tag requirements.
- **Plaintext vs Markdown and prompt paraphrase show no consistent effect.** Changing the prompt format from plaintext to Markdown or paraphrasing the system prompt produces no consistent performance trends; tested models demonstrate robust behavior across these variations.
