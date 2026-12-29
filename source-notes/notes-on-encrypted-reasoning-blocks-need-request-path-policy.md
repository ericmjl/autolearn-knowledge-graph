---
type: "source-note"
title: "Notes on: Encrypted Reasoning Blocks Need Request-Path Policy"
raw: "encrypted-reasoning-blocks-need-request-path-policy"
url: "https://www.deepinspect.ai/blog/encrypted-reasoning-block-replay-llm-api-cross-session-portability"
created_at: "2026-12-29T16:01:10Z"
updated_at: "2026-12-29T16:01:10Z"
---

# Notes on: Encrypted Reasoning Blocks Need Request-Path Policy

- Source: [[encrypted-reasoning-blocks-need-request-path-policy]]
- Link: <https://www.deepinspect.ai/blog/encrypted-reasoning-block-replay-llm-api-cross-session-portability>

## What it says

DeepInspect argues that encrypted reasoning blocks require an enforcement decision on the HTTP request that carries prompt and response data. The authors of the August 10, 2026 reasoning-trace research reported 315,320 decoded blocks from public repositories, including 367 PII artifacts and 182 credentials, and remediation by providers covers only the demonstrated extraction routes. Platform teams should govern reasoning objects as request-path data: routing, identity, classification, and policy belongs on the request path, because a gateway neither encrypts nor decrypts a provider reasoning object.

## Claims drawn from this source

- **Reasoning-trace research found blocks crossing sessions, users, and models within a provider family.** The authors of 'Stealing Reasoning Traces from Proprietary LLM APIs' reported on August 10, 2026 that encrypted reasoning blocks can be carried between sessions, users, and models in a provider family, based on 315,320 decoded blocks from public repositories.
- **The decoded blocks held 367 PII artifacts and 182 credentials.** The same report describes 315,320 decoded blocks from public repositories, including 367 PII artifacts and 182 credentials.
- **Providers remediated the demonstrated extraction routes, leaving publicly shared traces as separate exposure.** Providers remediated the demonstrated extraction routes, while publicly shared traces still create a separate exposure that platform teams should govern as request-path data.
- **Enforcement belongs on the HTTP request path, not in a product inventory.** A vendor inventory is a planning artifact, not an enforcement design; the request path tells a team what actually happened, so identity, data classification, model route, and policy version belong in the decision record.
- **A gateway neither encrypts nor decrypts a provider reasoning object.** Provider key management, envelope design, model-family compatibility, and the fixes for the demonstrated extraction paths belong to Anthropic, OpenAI, and Google; a gateway cannot enforce those.
- **DLP based on destination domain alone leaves the engine without context.** A finance analyst, a support agent, and a service account can send traffic through the same endpoint with different authorization context; the policy needs the application-supplied identity, prompt-level classification, and requested route.
- **The decision record should preserve identity, route, classification, policy version, outcome, and timestamp.** The decision record makes the next review materially shorter because the reviewer can retrieve the actual decision rather than infer it from application telemetry.
- **Response-side evaluation uses the same identity and policy context as prompt-side handling.** A response can expose sensitive text even where the original prompt appeared acceptable, so response-side evaluation and logging should use the same identity and policy context.
