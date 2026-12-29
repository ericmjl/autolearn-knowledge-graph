---
type: "raw-source"
title: "What makes harness design evaluation distinct from model capability evaluation? · research question answered from AI papers"
url: "https://inquiringlines.com/inquiring-lines/what-makes-harness-design-evaluation-distinct-from-model-capability-evaluation/"
url_aliases: []
url_sha256: "37f873b5417876e0"
fetched_at: "2026-12-29T14:07:07Z"
fetch_status: "ok"
added: "2026-12-29T14:07:07Z"
---

# What makes harness design evaluation distinct from model capability evaluation? · research question answered from AI papers

- What this is: Web page from Inquiring Lines, by Adrian Chan, dated 2026-07-04.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Which harness choice controls the harness-cost confound when comparing models across sealed harnesses?
- Link: <https://inquiringlines.com/inquiring-lines/what-makes-harness-design-evaluation-distinct-from-model-capability-evaluation/>

---

Comparing an AI 'wrapper' of prompts and tools to the raw model inside it is trickier than it sounds — why?
What makes harness design evaluation distinct from model capability evaluation?
This explores why judging a harness (the scaffolding of prompts, tools, context management and control code wrapped around a model) calls for different measurement habits than judging the model itself.
This explores why judging a harness — the prompts, tools, context management and control code wrapped around a model — is a different measurement problem from judging the model inside it. The short version from the corpus: a model score asks "how capable is this thing?", while a harness score asks "how much did this wrapper add, for this model, at this budget?" That second question has no answer without a comparison, and most of what can go wrong lives in the comparison.
The first difference is noise. On SWE-bench Verified, simply rerunning the same harness flips task outcomes about as often as swapping in a different one, so a claimed harness advantage means little without a rerun baseline Do harness comparisons on SWE-bench Verified measure real differences?. When three production harnesses were compared across five models, pass rates stayed inside that rerun variation, yet token cost moved up to threefold Does switching between coding harnesses change model accuracy?. So a harness evaluation that reports only accuracy can miss the one thing the harness actually changed. Cost is a first-class result here in a way it rarely is for model capability.
The second difference is that a harness has no value on its own; its value is conditional. Context management pays most under tight context windows, and planning shifts from helping weaker models succeed to saving stronger models money When does a coding harness component actually help agents?. The benefit of harness edits peaks at mid-tier models and declines for stronger ones, even though the ability to write useful edits is flat across tiers Does a stronger model make better harness updates?. The same holds for safety: a harness strict enough for one model over-blocks another Should safety harnesses be customized for each AI deployment?. A model benchmark aims at a number that travels; a harness result is always about a pairing.
Third, harness improvement is itself a search process, which creates confounds model evaluation doesn't face in the same form. If a harness was evolved through many trials, its gain has to be compared against simply spending the same budget searching on the task directly, otherwise better design and more effort are indistinguishable How should harness evolution gains be fairly compared?. And a harness tuned on a benchmark may just have absorbed that benchmark, which is why one approach evolves modules on separate data and tests them on unseen tasks to isolate improvements that are reusable modularrsi-answers-three-obstacles-to-generalizable-harness-self-improvement-wit.
Why this matters more than it sounds: the harness is increasingly where the gains are. In one set of trials across six frontier models, harness revisions drove improvements while heavier training lowered scores in eight of ten comparisons Does heavier training or harness fixes drive better model performance?, and a stronger model can nearly double a weaker one's performance just by building it a harness that moves shaky reasoning into deterministic code Can a stronger model transfer skills to a weaker one at test time?. That means many "model capability" numbers are quietly model-plus-harness numbers — and if self-improving AI arrives first through harness engineering, as one argument has it Will recursive self-improvement happen through harness engineering first?, telling the two apart becomes the measurement question that counts.
Sources 10 notes
On SWE-bench Verified, rerunning the same harness flips task outcomes as often as swapping harnesses. A 13-point accuracy gap is caught only half the time on typical task set sizes, requiring a rerun baseline to verify any claimed harness advantage.
Across three production harnesses and five models on SWE-bench Verified, switching harnesses shifted pass rates within normal rerun variation but changed token cost up to threefold. The cost difference came from fixed overhead in system prompts and tool schemas, multiplied by step count.
Context management's value decreases as window size increases because it mainly prevents overflow failures. Planning shifts from accuracy booster for weaker models to cost reducer for stronger ones. Tool choice depends on model's bash capability rather than tool count alone.
Weak and frontier models produce similarly useful harness updates, but only mid-tier agents gain substantially from them. Weak agents fail to activate or follow updates; strong agents have less headroom to improve.
Research shows that fixed expert-designed harnesses fail because domain-specific relations need protection and model capabilities vary. EvoSafeHarness achieves 82.8% utility at zero attack success by searching for model and domain-specific policies and enforcement code rather than copying defenses.
Show all 10 sources
Harness evolution is itself a search loop, so its reported gains must be compared against task-level search under identical feedback and inference budgets. Without this control, improvements are confounded between better design and more search effort.
ModularRSI shows that harness gains transfer when credit is assigned precisely to both responsible modules and recurring behavioral patterns. Modular evolution plus contrastive trajectory analysis achieved 2–5% transfer gains across domains and models.
Across six frontier models, harness fixes consistently improved performance while additional fine-tuning lowered scores in eight of ten comparisons. Claude agents that prioritized diagnosing and fixing harness failures achieved higher RSI-Index scores than GPT agents that trained longer on unchanged harnesses.
A strong builder model can write inference-time code scaffolds that nearly double a weak model's performance without parameter updates, primarily by offloading unstable reasoning into deterministic code and enforcing task structure.
Weng argues RSI's near-term path proceeds via optimization of the deployment harness—the system orchestrating execution, tool use, and planning—rather than models directly rewriting their weights. Evidence includes harness-dependent performance variation and deployed systems already containing the feedback mechanisms RSI requires.
Papers this line draws on 8
The research behind the notes this line reads — ranked by how closely each paper relates.
