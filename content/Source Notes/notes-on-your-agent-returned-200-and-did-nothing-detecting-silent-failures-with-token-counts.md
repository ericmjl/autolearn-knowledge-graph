---
type: "source-note"
title: "Notes on: Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts"
raw: "your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts"
url: "https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2"
created_at: "2026-12-02T08:02:13Z"
updated_at: "2026-12-02T08:02:13Z"
created: "2026-12-02T08:02:13Z"
date: "2026-12-02"
---
- Archived full text: [[your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Full archived text, with credits]]
- Link: <https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2>

## What it says

An agent run can return HTTP 200, spend tokens, and produce nothing: the failure is silent, which standard monitoring misses. The source maps three shapes of that failure (silent model refusal, whitespace or filler generation, quiet tool failure where the model returns an apology instead of a value), argues output token count and response content length are the canary rather than HTTP status, and gives a simple detector that flags runs where tokens were spent but the response is empty or undershot.

## Claims drawn from this source

- **HTTP 200 and a nonzero token count do not guarantee real output.** The call succeeded. Tokens were spent. Nothing usable came out: most observability tools watch only the HTTP call completing, and almost nobody watches the actual work happening in a way that matters.
- **Silent model refusal returns 200 with an empty response.** An agent asks the model to do something that brushes a boundary; the refusal policy triggers and the model returns HTTP 200, input_tokens around 450, output_tokens around 127, and a response that is empty or a short refusal like '[No response]'.
- **The model can generate whitespace that burns tokens with no content.** The model returns a completion that is all whitespace or filler with no actual content; output tokens go up while meaning doesn't (e.g. 300 input tokens, 89 output tokens, response of only whitespace).
- **Quiet tool failure yields an apology where a value was expected.** An agent calls a tool, the tool errors or returns nothing, and the model correctly generates a response explaining it could not do the thing; downstream code expected a value, not an apology, so the agent succeeded at speaking but failed at acting.
- **Output token count is the canary independent of HTTP status.** A genuinely empty response has an output token count near zero; a response that merely looks empty but contains content will burn tokens. HTTP 200 tells you infrastructure worked, output tokens above zero tell you the model generated something, and content length tells you whether there is signal or only noise.
- **A three-part detector flags SILENT_FAILURE and UNDERSHOOTING.** The detector checks http_ok (status 200), tokens_spent (output_tokens > 0), and has_content (response stripped longer than a min threshold): http_ok plus tokens spent but no content is SILENT_FAILURE; tokens spent below expected minus a threshold is UNDERSHOOTING.
- **Plain logging misses silent failures; instrument token counts as metrics.** A crash tells you something broke, but a success that produced nothing quietly corrupts pipelines, skips records, or leaves a user waiting. Log output token count alongside every response, flag runs where tokens are spent but the response length is suspiciously small, and trace downstream failures back to whether the agent really produced output.

## Entities mentioned

- [[Entities/Concept/http-200|HTTP 200]] (Concept)
- [[Entities/Concept/http-status|HTTP status]] (Concept)
- [[Entities/Concept/plain-logging|Plain logging]] (Concept)
- [[Entities/Concept/quiet-tool-failure|quiet tool failure]] (Concept)
- [[Entities/Concept/silent-failure|silent failure]] (Concept)
- [[Entities/Concept/silent-model-refusal|Silent model refusal]] (Concept)
- [[Entities/Concept/undershooting|UNDERSHOOTING]] (Concept)
- [[Entities/Concept/whitespace-or-filler-generation|whitespace or filler generation]] (Concept)
- [[Entities/Method/three-part-detector|three-part detector]] (Method)
- [[Entities/Metric/output-token-count|Output token count]] (Metric)
- [[Entities/Metric/token-counts|token counts]] (Metric)
