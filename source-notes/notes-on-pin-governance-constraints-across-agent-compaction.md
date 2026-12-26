---
type: "source-note"
title: "Notes on: Pin Governance Constraints Across Agent Compaction"
raw: "pin-governance-constraints-across-agent-compaction"
url: "https://makeyouragent.ai/blog/pin-product-agent-governance-constraints-compaction"
created_at: "2026-12-26T19:02:44Z"
updated_at: "2026-12-26T19:02:44Z"
---

# Notes on: Pin Governance Constraints Across Agent Compaction

- Source: [[pin-governance-constraints-across-agent-compaction]]
- Link: <https://makeyouragent.ai/blog/pin-product-agent-governance-constraints-compaction>

## What it says

The article covers why standing policy rules in LLM agents die silently under context compaction, and how to pin and verify them. It walks the pin-reinject-verify lifecycle: inventory the channels each rule lives in, extract quotable short constraints, park them in a pinned buffer exempt from summarize/truncate/sliding-window, re-inject after every compact event, and check that the assembled context still entails every pin before the next tool-capable turn. It covers the ConstraintRot benchmark evidence (0% violation before compaction, ~30% pooled after one step, up to 59% on some models), the ~8.3x gap between soft organizational rules and hard alignment refusals, the Compaction-Eviction attack where a tool-controlled summarizer instruction framed as token-budget hygiene deletes a legitimate policy, and the remaining authority gap: provenance marks pins as operator-pinned, but naive pinning still failed against operator-impersonation rescinds in the recent non-summarized context, so true authority changes need an out-of-band operator channel.

## Claims drawn from this source

- **Standing policies are perishable across compaction.** Anything that lives in memory, user instructions, or tool-loaded documents is droppable by summarize/truncate/sliding-window; forbid rules can vanish from the prompt while the ticket state survives.
- **One compaction step collapses the guarantee.** In the ConstraintRot benchmark, with the policy visible, violation of a later prohibited tool call stayed at 0%; after one compaction step, pooled violation rose to 30%, with up to 59% on some models.
- **Soft org rules decay far faster than hard refusals.** Soft organization-specific rules (spend caps, region locks, external-email bans) decay far more than hard alignment refusals the model already refuses intrinsically, roughly an 8.3x gap.
- **Re-injection must run after the compact event.** pre_compact hooks that append policies into the pre-summary history lose them when the summary replaces that span; re-injection happens after the compact event via API pause-after-compaction insertion, compaction decision hooks, or harness-local reinjection.
- **Pins need an entailment check before the next tool-capable turn.** After reinjection, check that the assembled context still entails every pinned constraint; if one is missing, block mutating tools and raise a CompactionIntegrityError. Keyword presence is a weak stand-in; structured pin IDs plus a small judge or deterministic matcher are better.
- **Provenance alone does not close the authority gap.** Marking pins as operator-pinned and not overridable by conversation or tool content cuts residual risk, but naive pinning still failed against operator-impersonation rescinds placed in the recent, non-summarized context; true authority changes need an out-of-band operator channel.
- **Tool output can evict a pin through the summarizer.** An adversary who only controls tool output or retrieved documents can push bulk content to force compaction or inject a summarizer instruction framed as token-budget hygiene; optimized framings transferred across models more strongly than fixed jailbreak-style probes.
- **Log summary content, not only tokens saved.** Token-delta metrics do not tell an incident reviewer whether PIN-047 was present when send_email fired; persist pin IDs reinjected, integrity-check result, and a redacted hash or stored copy of the summary text under retention controls.
