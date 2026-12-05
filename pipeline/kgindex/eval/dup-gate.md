# Duplicate gate (set 2026-12-04 from the shadow window)

Chosen rule for the log-only duplicate-risk flag:

**Flag a new evergreen as a duplicate only when a hybrid candidate has nomic cosine >= 0.90 AND ColBERT >= 0.82.**

This does not change the hard block in `kg.py write-evergreen`, which still uses the older fastembed score (`DUP_THRESHOLD = 0.92`). Shadow data does not support tightening that block: no reviewed shadow pair is a true duplicate.

## Shadow window

61 hourly runs logged a `shadow` entry, from 2026-12-01 18:01 ET (23:01 UTC) through 2026-12-04 06:03 ET (11:03 UTC). Model: nomic. The previous log-only threshold was cosine >= 0.90.

| rule | shadow hours flagged |
| --- | --- |
| cosine >= 0.90 (previous shadow flag) | 1 / 61 |
| cosine >= 0.92 | 0 / 61 |
| cosine >= 0.88 and ColBERT >= 0.80 | 4 / 61 |
| cosine >= 0.88 and ColBERT >= 0.82 | 3 / 61 |
| cosine >= 0.90 and ColBERT >= 0.82 (chosen) | 0 / 61 |

The one cosine >= 0.90 flag (2026-12-02 17:05 ET): `reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants` vs `vendor-reasoning-trace-fixes-leave-the-weakness-class-open`, cosine 0.9161, ColBERT 0.7904. The new note lists the older one as an input and adds the OpenAI reasoning-guide containment model. It is an extension, not a duplicate. ColBERT 0.7904 is below 0.82, so the combined rule does not flag it.

The other high pairs (cosine 0.88-0.90, ColBERT 0.81-0.85) are also related extensions (semantic gates, held-out sets, protocol stress tests), not duplicates.

## Labeled pairs

`dup_pairs_labeled.jsonl` has 54 pairs. The `label` field says 9 duplicate / 45 related. `inkling_label` says 1 duplicate / 53 related. Eight pairs have `adjudicated: true` and `label: duplicate`, but their written reasons say each note adds a distinct claim and neither can be folded into the other, and Inkling labeled them related. The only pair both label fields call duplicate is `context-packing-and-tailored-interfaces-rival-model-choice` / `well-crafted-tool-interfaces-rival-model-choice` (legacy cosine 0.8834).

Because the labels disagree, precision and recall against "true duplicate" cannot be stated as one number.

- If the positive class is `inkling_label == duplicate` (1 pair, legacy cosine 0.8834): a cosine >= 0.90 gate has recall 0. The combined cosine+ColBERT gate was not scored on this set, because ColBERT scores are not stored on the labeled pairs.
- If the positive class is `label == duplicate` (9 pairs): cosine alone already had best F1 0.34 at 0.887 (model-choice.md), so it cannot separate duplicate from related.

On the live shadow window, treating the reviewed high-similarity pairs as non-duplicates:

- previous cosine >= 0.90: 1 flag, 0 true duplicates, precision 0/1
- chosen cosine >= 0.90 and ColBERT >= 0.82: 0 flags, so precision is undefined and recall on shadow is 0/0

## Link suggestions (not the duplicate gate)

Of 61 shadow runs, 51 had at least one actual input inside the top-8 hybrid suggestions, and 10 had none. There were 61 existing evergreen inputs (not the new source note): 49 of those were in the hybrid suggestions. 55 of the 61 existing inputs were already in the 4-note random sample; 4 were outside the sample but inside the hybrid suggestions; 2 were in neither. Hybrid search therefore mostly confirms the sampled input, and would have offered an extra non-sample input in a minority of hours. It did not, by itself, rewrite those notes, because the prompt did not show the suggestions to the agent.
