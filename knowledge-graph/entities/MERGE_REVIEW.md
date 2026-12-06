# Merge candidates for review

Each pair below is two entity names that look similar but were not merged automatically. Only plural/singular variants and exact acronym expansions are merged automatically.

Eric reviewed a first batch on Dec 4, 2026. Those decisions are in the section below, in `aliases.json` (`status` on each candidate, plus `rejected_merges` for the keep-separate pairs), and have been applied to the entity graph. The rest of the list is still pending.

The first 14 are the candidates from the 20-note sample. The later ones were added while the backfill processed more notes.

## Decisions (2026-12-04)

### Merged

The more specific name is canonical. The other name is kept as an alias.

| Canonical | Alias | Entity id |
|---|---|---|
| Claude Sonnet-4.5 | Sonnet 4.5 | `claude-sonnet-4.5` |
| LLM-as-a-judge | LLM judges | `llm-as-a-judge` |
| encrypted reasoning blocks | Encrypted blocks | `encrypted-reasoning-blocks` |
| AUROC | AUC | `auroc` |
| SWE-Bench Verified | SWE-Bench | `swe-bench-verified` |

### Kept separate (reviewed-distinct)

These stay as distinct entities. They are recorded in `aliases.json` as `rejected_merges` so they will not be auto-merged or re-proposed.

| A | B | Why |
|---|---|---|
| GPT-4 | GPT-5 | Different model versions. |
| online evaluation | offline evaluation | Opposites that the HoneyHive note contrasts. |
| calibration | recalibration | Calibration in general, versus repeating it on new data. |
| Qwen3.8-27B | Qwen 3 8B | Different model sizes (27B vs 8B). |

## From the 20-note sample (14)

| # | A | B | Status | Context |
|---|---|---|---|---|
| 1 | leave-one-out attribution | leave-one-out testing | pending | Both are about checking a contribution ledger by removing one part. Probably the same method. |
| 2 | held-out partition | held-out evaluation | pending | A held-out partition is the data split; held-out evaluation is the check that uses it. Related, but not the same thing. |
| 3 | held-out splits | held-out partition | pending | Both name the held-out data split. Probably the same. |
| 4 | GPT-4 | GPT-5 | reviewed-distinct (2026-12-04) | Different model versions. Keep separate. |
| 5 | memory lifecycle | lifecycle | pending | "Lifecycle" appears in the title "A compiled wiki needs a lifecycle...". It may mean the memory lifecycle, or the wiki lifecycle in general. |
| 6 | confidence scoring | confidence | pending | One is the scoring step in the memory lifecycle; the other is a page's confidence score. Probably related but distinct. |
| 7 | online evaluation | offline evaluation | reviewed-distinct (2026-12-04) | Opposites that the HoneyHive note contrasts. Keep separate. |
| 8 | LLM judges | LLM-as-a-judge | merged (2026-12-04) as LLM-as-a-judge | Probably the same: the judges, and the practice of using an LLM as a judge. |
| 9 | Sonnet 4.5 | Claude Sonnet-4.5 | merged (2026-12-04) as Claude Sonnet-4.5 | The same model, with and without the "Claude" prefix. |
| 10 | encrypted reasoning item | encrypted reasoning blocks | pending | "Item" is OpenAI's API field name; "blocks" is the NSFOCUS incident-case wording. Probably the same thing. |
| 11 | Encrypted blocks | encrypted reasoning blocks | merged (2026-12-04) as encrypted reasoning blocks | Short form of the same blocks. |
| 12 | account enforcement | access or reinforcement | pending | Different ideas: OpenAI's enforcement response, and the access that resets memory decay. The match came from similar spelling. Keep separate. |
| 13 | online evaluators | online evaluation | pending | The tools that run online evaluation, versus the practice. Related. |
| 14 | calibration | recalibration | reviewed-distinct (2026-12-04) | Calibration in general, versus repeating it on new data. Related but distinct. |

(The hyphen/space pair "chain of thought" / "chain-of-thought" was merged automatically and is not listed.)

## Added by the backfill

| # | A | B | Status | Context |
|---|---|---|---|---|
| 15 | SWE-Bench Verified | SWE-Bench | merged (2026-12-04) as SWE-Bench Verified | A curated subset of SWE-Bench. Merged on review, with the more specific name kept as canonical. |
| 16 | calibration gate | calibration | pending | The sampled-judges note's gate, versus calibration in general. Related. |
| 17 | Lifecycle | memory lifecycle | pending | Same pair as #5, found from another note. |
| 18 | Qwen3.8-27B | Qwen 3 8B | reviewed-distinct (2026-12-04) | Different model sizes (27B vs 8B). Keep separate. |
| 19 | Meta-Harness | TransHarness | pending | Two different harness optimizers compared in one note. Keep separate. |
| 20 | Self-Harness | Meta-Harness | pending | Two different harness methods in the same comparison. Keep separate. |
| 21 | AUC | AUROC | merged (2026-12-04) as AUROC | AUC often means the area under the ROC curve, but it can mean other curves. Merged on review. |
| 22 | false-pass rate | pass rate | pending | Different metrics: how often a bad result passes, versus how often results pass. Keep separate. |
| 23 | failure taxonomy | failure-mode taxonomy | pending | Probably the same idea, worded two ways. |
| 24 | average pass rate | false-pass rate | pending | Different metrics. Keep separate. |
| 25 | Adaptive delegation | adaptive allocation | pending | Delegation of work to agents, versus allocation of a budget. Probably different. |

Further candidates may appear in `aliases.json` as the backfill continues. They stay pending until they are reviewed.
