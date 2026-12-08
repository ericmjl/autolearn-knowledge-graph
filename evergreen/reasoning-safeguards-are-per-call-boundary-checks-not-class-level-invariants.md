---
type: "evergreen"
title: "Reasoning safeguards are per-call boundary checks, not class-level invariants"
created_at: "2026-12-02T22:04:52Z"
updated_at: "2026-12-02T22:04:52Z"
inputs: ["notes-on-reasoning-models-openai-api", "vendor-reasoning-trace-fixes-leave-the-weakness-class-open"]
provenance_urls: ["https://developers.openai.com/api/docs/guides/reasoning", "https://www.csoonline.com/article/4240662/openais-august-fix-for-theft-of-reasoning-traces-was-quickly-bypassed.html", "https://simonwillison.net/2026/Aug/11/stealing-reasoning-traces/", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://xint.io/blog/compaction-smuggling-reasoning-traces"]
refutation_status: "untested"
answers_questions: ["How do vendors design compaction endpoints to avoid becoming a decryption oracle for encrypted reasoning traces?"]
links: [{"to": "vendor-reasoning-trace-fixes-leave-the-weakness-class-open", "rel": "extends", "why": "Note A builds on Note B’s attack-side observation by adding the per-call boundary-check/class-invariant framing and broader containment model."}, {"to": "context-binding-closes-replay-not-the-evidence-gap", "rel": "extends", "why": "B builds on A’s point that binding/fixes close replay but not the underlying gap, adding the mechanism and scope: per-call boundary checks do not establish a class-level invariant, and compaction/server-side steps can re-enter the same weakness."}]
---

# Reasoning safeguards are per-call boundary checks, not class-level invariants

Agent synthesis

OpenAI guards its reasoning surface with a chain of per-call boundary checks, not a class-level invariant. [[notes-on-reasoning-models-openai-api|The guide]] for reasoning models documents encrypted reasoning items as opaque, replayable state that can only be reused within the same model family, removes them when the organization, user, or family crosses a boundary, and drops them when the conversation prefix changes or a safety_identifier changes. Compaction is handled the same way: the standalone /responses/compact endpoint rejects histories containing configuration updates, automatic compaction emits a fresh update after the compaction item, and explicit compaction needs a compaction_trigger followed by a restated configuration_update. Containment is re-derived at each call, not enforced as a class invariant over the reasoning asset.

[[vendor-reasoning-trace-fixes-leave-the-weakness-class-open|The existing note]] on vendor fixes makes the complementary observation from the attack side: the August fix tied reasoning blocks to their originating model, which stopped cross-model replay, but compaction smuggling bypassed exactly that boundary because the compaction step already reads decrypted reasoning and takes client instructions. OpenAI's own documentation shows the same pattern in the other direction: every containment mechanism is a per-call check, family, prefix, identifier, compaction rejection, and each one survives only while the next surface stays inside it (see: [[encrypted-reasoning-traces-replay-as-trusted-state-across-sessions|encrypted reasoning traces replay as trusted state across sessions]]). The August fix and the October 23 fix both patched the reported path; the class of weakness, a server-side step that reads decrypted reasoning and takes client instructions, is untouched by per-call checks.

The synthesis sits in the gap between the two inputs. The doc's containment model treats reasoning as portable state with a catalog of invalid-state triggers; the Xint disclosure shows that any new server-side step that reads the decrypted state is a fresh perimeter. The opaque encrypted_content, the all_turns/current_turn distinction, and the 25,000-token buffer all assume the item stays put and replays consistently, which compaction and session portability re-enter with new surfaces. The token accounting in the doc is the other half: reasoning tokens occupy context and bill as output, so any client that keeps forcing the surface to carry large state pays for the machinery the vendor built to make that state unusable.

Treat every encrypted reasoning or compaction item as portable ciphertext, test the reasoning surface for class-level weakness rather than trusting the point fix, and retest it whenever a new feature on that surface ships. Keep reasoning state inside one model family and one organization boundary, store the encrypted blob, never the summary, and never treat a vendor's "fixed" notice as closure of the class.

## Where it comes from

- [[notes-on-reasoning-models-openai-api|Reasoning models | OpenAI API]]

## What this builds on

- [[vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]]

## How it relates

- Extends [[vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]]: Note A builds on Note B’s attack-side observation by adding the per-call boundary-check/class-invariant framing and broader containment model.
- Extends [[context-binding-closes-replay-not-the-evidence-gap|Context binding closes replay, not the evidence gap]]: B builds on A’s point that binding/fixes close replay but not the underlying gap, adding the mechanism and scope: per-call boundary checks do not establish a class-level invariant, and compaction/server-side steps can re-enter the same weakness.
