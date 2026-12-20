---
type: "raw-source"
title: "LLM Evaluation Infrastructure: The Complete Guide"
url: "https://blog.prompt20.com/posts/eval-infrastructure/"
url_aliases: []
url_sha256: "38b0cb4f28b511c7"
fetched_at: "2026-12-20T13:02:00Z"
fetch_status: "ok"
added: "2026-12-20T13:02:00Z"
---

# LLM Evaluation Infrastructure: The Complete Guide

- What this is: Web page from Prompt20 Blog, dated 2026-05-11.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: question 0: paired pass^k nightly gate honesty under subsampling
- Link: <https://blog.prompt20.com/posts/eval-infrastructure/>

---

All posts
LLM Evaluation Infrastructure: The Complete Guide
Evaluating LLMs honestly: why aggregate benchmarks lie, how contamination distorts scores, protocol sensitivities, agentic evals, and credible workload evals.
A benchmark number is a summary statistic over a fixed dataset evaluated with a fixed protocol. Each of those three words (summary, fixed, protocol) hides assumptions that turn out to matter enormously when you try to compare models or predict how one will behave on your workload.
The field is awash in benchmark numbers. Press releases tout single-percentage improvements. Leaderboards reshuffle weekly. The signal-to-noise ratio of public benchmarks is the worst it's ever been, even as serious evaluation has become more important than ever.
The take: public benchmarks are marketing; workload evals are engineering. Treat them differently. Aggregate scores on contaminated public benchmarks (any benchmark public long enough to matter is contaminated, per the contamination literature cited below) are coarse signal for tracking the field. They are not a basis for production decisions. The only number that reliably predicts how a model will behave on your workload is a measurement of how the model behaves on your workload. If you don't have that, your decisions are based on the wrong evidence.
This is an engineering playbook for defending a model-selection decision in a room where the answer matters: what public benchmarks (HELM, MMLU-Pro, GPQA, SWE-bench, LiveCodeBench, Chatbot Arena, FrontierMath) actually measure and where they break; static leaderboards vs live arenas; contamination as a quantifiable phenomenon; the protocol sensitivities that explain why two papers report different numbers for the same benchmark; statistical practice that survives peer review; and the discipline of building internal eval harnesses that predict deployment behavior. Pair with LLM serving, agent serving, reasoning model serving, and synthetic data and distillation to close the loop from eval signal to training and serving decisions. For the methods that show up inside a modern eval harness, see LLM-as-a-judge evaluation and how to red-team an LLM.
Table of contents
Quick comparison: eval approaches
This guide sits next to the rest of the serving and training stack: LLM serving for the inference path you're testing, agent serving infrastructure for trace-based evals on tool-using systems, reasoning model serving for evaluating long-CoT outputs, post-training for closing the loop from eval signal into model updates, and synthetic data and distillation for using eval failures as training data.
Mental model: LLM evaluation in one minute
The problem has a name: the offline/online gap. Your benchmark says model A wins; production says model B. The gap is what separates "we ran an eval" from "we ran an eval that predicts deployment behavior." Almost everything else in this guide (contamination, protocol sensitivity, judge calibration, agent rollouts) is a tactic for shrinking that gap.
Think of evaluation as signal separation, not score reporting. A benchmark number is a mixture: true capability + protocol artifact + dataset contamination + sampling noise + judge bias. Aggregate scores collapse those terms; honest eval keeps them separate. The job is to design a harness where the residual after subtracting the noise terms is small enough to make decisions on.
The production one-liner that ties the loop together looks like this:
# pin the protocol, separate the signals
results = harness.run(
    model=candidate,
    suite=workload_suite,            # your traffic, stratified
    decoding={"temperature": 0.0, "max_tokens": 1024},
    judge=judge_model, judge_seed=42,
    n_samples_per_item=3,             # variance estimate
)
gate = ci_lower_bound(results) > baseline_metric  # ship/no-ship
The sticky number: MT-Bench inter-judge agreement runs around 81% between GPT-4-class judges and trained human raters (Zheng et al., 2023). That is the ceiling for LLM-as-judge as a substitute for humans on chat-style tasks, high enough to be useful, low enough that a 1-point MT-Bench delta is noise, not signal. Any eval claim that ignores this number is over-reading its own data.
The eval landscape in 2026
By 2026 the eval ecosystem has split into four mostly-independent layers, and confusion between them is the single biggest source of bad arguments.
Layer 1, static academic benchmarks. The lineage of HELM (Liang et al., 2022), BIG-bench (Srivastava et al., 2022), and MMLU (Hendrycks et al., 2020). These are large fixed datasets with frozen items. They are heavily contaminated for any modern frontier model, but they are the only artifacts that allow comparison to historical numbers. MMLU-Pro (Wang et al., 2024) is the canonical "harder MMLU" successor, and its paper doubles as an audit of the original: 350 incorrect answers, 1,953 options wrongly marked as distractors, 385 bad questions, and prompt sensitivity of 4-5 points. See MMLU-Pro. GPQA-Diamond (Rein et al., 2023) is the canonical graduate-level science benchmark, and at 198 items its top-of-leaderboard differences are inside the binomial error bar; GPQA Diamond works the arithmetic and the expert baseline. FrontierMath (Glazer et al., 2024) is the current "we still can't solve this" math benchmark, with items written by professional mathematicians and held out from public release. It is also the cleanest demonstration that construction is not the binding constraint: the funder had access to most problems and the vendor's announced 25.2% became 10% (±2%) when the benchmark's own authors ran it. See FrontierMath.
Layer 2, live human-preference arenas. Chatbot Arena (Chiang et al., 2024), run by LMSYS, is the dominant entry. Users blind-vote between two model responses; an Elo system aggregates. AlpacaEval, MT-Bench (LLM-as-judge), and vendor-hosted equivalents like Vellum, Scale's SEAL leaderboard, and Artificial Analysis sit alongside. Live arenas resist contamination by construction (prompts are not published), but they're biased toward chat-style preferences and reward verbosity and confident tone. The gaming moves to submission policy instead: one provider was documented testing 27 private variants before a launch and publishing selectively, and two labs hold roughly 40% of all arena data. See LMArena, and AI benchmarks explained for the nine-benchmark synthesis.
Layer 3, code and agent benchmarks with execution feedback. HumanEval (Chen et al., 2021) was the original; it is now thoroughly contaminated. LiveCodeBench (Jain et al., 2024) addresses contamination by rolling its problem window monthly. SWE-bench (Jimenez et al., 2023) and SWE-bench Verified are the canonical agent-coding benchmarks: real GitHub issues, real test suites, real patches. They are also the clearest worked example of a benchmark going wrong in both directions at once, with unsolvable instances alongside instances whose answer sits in the issue text; SWE-bench walks the record, up to OpenAI retiring Verified. Aider's polyglot benchmark and TerminalBench sit alongside.
Layer 4, internal eval harnesses. Each serious deployment runs its own. These are not benchmarks in the academic sense; they are workload-conditioned regression suites. They are the only numbers that matter for production decisions.
The harness ecosystem. EleutherAI's lm-evaluation-harness is the de-facto standard for reproducing static benchmarks. HELM is the most rigorous protocol-document framework. OpenAI's evals, Anthropic's internal eval tooling (partially open-sourced as inspect_ai via the UK AISI), and frameworks like Promptfoo, Braintrust, LangSmith, and Weights & Biases Weave handle the workload-eval layer. For agent eval specifically: AgentBench, OSWorld, WebArena, and the SWE-bench harness.
Quick comparison: harness frameworks
Default pick for new harness work in 2026: inspect_ai as the framework, with a custom item store and scoring scripts. If you already use LangSmith or Braintrust for observability, the integrated eval features are often good enough to avoid running two systems. Public-benchmark reproduction is lm-evaluation-harness.
Who runs what. Frontier labs (Anthropic, OpenAI, Google DeepMind, Meta, xAI, DeepSeek, Alibaba Qwen) publish on all four layers. Application teams should mostly ignore Layer 1, watch Layer 2 weekly, gate releases on Layer 3 if relevant, and build Layer 4. The rest of this guide is mostly about Layer 4, with the static benchmarks treated as context.
What a benchmark actually measures
A benchmark has three components, each carrying assumptions:
The items. A list of inputs the model must respond to. Sampled from some distribution, typically whatever the benchmark's authors thought was important.
The scoring rule. A function from (model output, item) to a score. Exact-match, multiple-choice accuracy, model-graded similarity, etc.
The aggregation. A way to combine per-item scores into one number, usually a mean.
A benchmark score is a function of all three. Change any of them and the number changes.
What this means in practice
- A model that's great on the benchmark's specific distribution may not be on yours.
- A model that gets full credit for matching a canonical answer may produce other correct answers that get zero.
- A model that aces easy items and fails hard ones gets the same score as one with the opposite profile.
Two models with the same benchmark score on the same dataset can still diverge sharply on real workloads. The benchmark is a lossy summary.
Static benchmarks vs live arenas
The two dominant evaluation paradigms in 2026 are static benchmarks and live arenas, and they answer different questions.
Static benchmarks
A static benchmark is a fixed dataset evaluated with a fixed protocol. MMLU-Pro, GPQA-Diamond, SWE-bench, HumanEval, MATH, GSM8K, LiveCodeBench (rolling-window static), FrontierMath. The benchmark publishes items, gold answers, and a scoring script. Anyone can run the same eval and get a comparable number, provided they use the same protocol.
Strengths:
- Reproducible. A claimed score can be verified.
- Comparable across labs and across time.
- Cheap to run after the first time.
Weaknesses:
- Contamination accumulates. Any benchmark public for more than a year is partially in the training set of any well-resourced model.
- Goodhart pressure: labs optimize for the benchmark.
- Fixed distribution: doesn't track new use cases.
Live arenas (Chatbot Arena, LMSYS, AlpacaEval, Vellum)
A live arena solicits judgments on novel inputs. Chatbot Arena, run by LMSYS, is the canonical example: a user types a prompt, two anonymized models respond, the user picks the better one. Aggregating millions of these votes via the Bradley-Terry model produces Elo-style ratings. The full methodology is in Chiang et al., 2024.
AlpacaEval automates this with LLM-as-judge on a fixed prompt set, calibrated against human preferences. Vellum, Artificial Analysis, and Scale SEAL operate proprietary equivalents focused on enterprise tasks. Internal A/B tests at scale (e.g., what providers run during a model rollout) are private live arenas.
Strengths:
- Reflects what users actually want from a chat model.
- Contamination-resistant: prompts aren't published in bulk.
- Updates continuously.
Weaknesses:
- Reward verbosity, confident style, formatting tricks that don't reflect underlying capability.
- Bias toward chat use cases over agentic, long-form, or code.
- User population isn't representative of any single deployment's users.
- Cannot be reproduced by a third party.
Which to trust for what
Healthy practice is to look at all three layers (static, arena, internal) and treat disagreement between them as informative. A model that's #1 on Arena but middling on GPQA is a chat-tuning win, not a capability win. A model that crushes GPQA but ranks low on Arena is competent but stylistically off-putting.
Pass@k vs single-shot scoring
For tasks with verifiable answers (code, math, structured outputs), there is more than one way to measure "did the model solve it." The choice changes leaderboard order.
Pass@1 (single-shot)
The model generates one attempt per problem. Score is the fraction solved.
- Cheapest. Most leaderboards default here for the headline.
- High variance on sample sets of a few hundred items.
- Sensitive to temperature and other decoding parameters.
Pass@k
The model generates k attempts per problem. The problem counts as solved if any attempt passes. HumanEval's original paper (Chen et al., 2021) defined an unbiased estimator for pass@k from a larger sample of n attempts.
- pass@10 and pass@100 measure the model's coverage, the breadth of solutions it can produce.
- A model with high pass@1 but low coverage is brittle. A model with low pass@1 but high pass@10 has the ideas but can't pick them.
- Real production deployments rarely sample 10 times per query, so pass@1 is the operationally relevant number. But pass@k informs how much best-of-N or self-consistency will help.
Maj@k (self-consistency)
Generate k attempts, take the most common answer. For math and multiple-choice this is competitive with pass@k at the same compute.
Best-of-N with a verifier
Generate N, use a verifier (test suite, reward model, judge) to pick. Distinct from pass@k because the verifier may pick a wrong answer. The ceiling is pass@N; the floor is pass@1.
What to report
For a credible eval write-up: pass@1 with a stated temperature, plus pass@k for at least one larger k if compute allows, plus the standard error on each. Single-temperature pass@1 with no confidence interval is the minimum threshold for taking a number seriously.
Contamination and how vendors handle it
Models are trained on web-scraped corpora. Benchmarks are published on the web. The intersection grows over time.
A model that has seen the benchmark's items during training will score higher on them than its actual capability warrants. The effect is real, measurable, and rarely accounted for in headline numbers.
How big is the effect
Estimates vary. Documented contamination effects range from negligible (some benchmarks, some models) to dramatic, 10+ point inflation on aggregate scores.
The problem is that you don't know which case you're in without careful analysis. The benchmark's authors can release contamination reports; not all do.
Mitigations
Held-out items. Some items kept private. Works only as long as they stay private, eventually they leak.
Recent benchmarks. Created after a model's training cutoff. Works briefly, but as the model is retrained, the freshness window shrinks.
Decontamination. Filter training data to remove known benchmark items. Catches exact matches; misses paraphrases.
Behavioral checks. Compare model behavior on original items vs perturbed versions. A model that memorized will perform much better on the original. Large gaps suggest contamination.
Decision-relevant deltas. If two models score within 2 points on a contamination-suspect benchmark, that delta is probably below the contamination noise floor. Don't make decisions on it.
The honest position
Any benchmark that's been public for more than a year, in a domain that's been widely scraped, is partially contaminated for any well-resourced model trained on web data. Some are more contaminated than others.
Treat benchmark numbers as upper bounds when contamination is plausible.
How specific vendors handle contamination
The major labs publish contamination protocols that range from rigorous to gestural.
- Anthropic publishes contamination analyses in some model cards: substring matches between benchmark items and training data, with reported decontamination passes before training.
- OpenAI has discussed contamination protocols in GPT-4 and later technical reports, generally via 50-character substring matching against benchmark items.
- DeepSeek publishes contamination analyses in technical reports, including on R1's training data (arXiv:2501.12948).
- Meta publishes contamination scores per benchmark in Llama model cards, distinguishing exact matches from n-gram overlaps.
- Google DeepMind runs the most thorough public protocol on Gemini technical reports, including held-out replicas of public benchmarks.
What contamination scores don't capture: paraphrase contamination, contamination via discussion of benchmark items in tutorials and blog posts, and contamination via synthetic data generated from teacher models that themselves saw the items. These are real effects that no published methodology fully addresses.
The freshness arms race
Benchmarks designed to resist contamination have a built-in expiration. LiveCodeBench rolls its problem window. FrontierMath holds items private. Chatbot Arena uses unpublished user prompts. The Humanity's Last Exam benchmark is constructed from new expert-written items each year.
The cost of freshness is comparability. A benchmark whose items change over time can't be compared cleanly across model generations. The field is gradually accepting this trade.
Protocol sensitivity
Two papers can run "the same" benchmark and report different numbers. The protocol matters.
Where protocols differ
Prompt template. Few-shot examples or zero-shot? Which examples? In what format?
Decoding parameters. Temperature 0 (greedy) or sampling? Top-p, top-k? Beam search?
Output parsing. How is a free-form completion reduced to a label? What if the model declines to answer?
System prompt. Yes or no? What content?
Re-tries. Does the harness re-prompt if the output is malformed?
For a well-tuned model, swapping the prompt template can move scores by several points on a standard benchmark. Different harnesses (lm-eval-harness vs HELM vs custom) often produce systematically different numbers.
What this means
A benchmark number without a documented protocol is approximate at best, misleading at worst.
When comparing models from different papers / press releases, check that the protocol is the same. If they don't say, assume incomparability.
Common protocol gotchas
- Multiple-choice benchmarks: extracting the answer letter is non-trivial when the model writes paragraphs.
- Math benchmarks: equivalence (e.g., "0.5" vs "1/2") is hard to detect.
- Code benchmarks: which test cases? In what environment? With what compile flags?
The benchmark's published protocol should specify these. In practice many don't.
Goodhart's law and metric targeting
Goodhart's law: when a measure becomes a target, it ceases to be a good measure.
Applied to LLM benchmarks: once a benchmark is widely cited, optimization pressure flows toward it. Training mixes shift, fine-tuning data targets the benchmark's style, evaluation feedback tunes the model to its format. The benchmark's score rises faster than underlying capability.
Concrete manifestations
Format optimization. A model trained to answer multiple-choice in a specific way scores higher than its underlying knowledge warrants.
Training-data overweighting. The model sees disproportionate amounts of benchmark-like data, becoming a specialist in the benchmark's distribution.
Off-target degradation. Heavy optimization toward a narrow benchmark can degrade performance on adjacent tasks the benchmark doesn't cover.
Defenses
Rotating benchmarks. New ones replace old. Buys time before Goodhart sets in.
Held-out adversarial items. Items designed to defeat memorization or shallow pattern matching.
Composite metrics. Many benchmarks together; harder to game all simultaneously.
Process metrics. Reasoning quality, calibration and refusal behavior, alongside final accuracy.
None of these fully solves it. Goodhart's law is structural: any public number eventually gets gamed.
Public benchmarks: what they're good for
Public benchmarks are not useless. They're useful for specific purposes.
Good uses
- Coarse comparison. A model 10+ points higher on a serious benchmark is probably actually more capable. Even with contamination noise, that's signal.
- Tracking the field's trajectory. Aggregate scores across benchmarks over years tell a real story about progress.
- Sanity-checking custom evals. If your custom benchmark gives a counterintuitive result, comparing on a public one can catch evaluation bugs.
- Common vocabulary. When discussing models with peers, "scores 78 on MMLU-Pro" is a more useful shorthand than long descriptions.
Bad uses
- Fine-grained ranking among similar models. Differences of <3 points are within protocol and contamination noise.
- Predicting workload-specific performance. A benchmark's distribution is probably not your distribution.
- Justifying production decisions. "Model X scores higher on benchmark Y, so we should ship it" is rarely sound on its own.
Worth knowing in 2026
- MMLU-Pro: harder successor to MMLU, partly addresses Goodhart on the original.
- GPQA: graduate-level Q&A. Less prone to memorization than older benchmarks.
- LiveCodeBench: rolling-window coding evaluation that turns over to avoid contamination.
- HELM: comprehensive multi-task framework with explicit protocols.
- BIG-Bench Hard: challenging subset of BIG-Bench.
- AIME / MATH / GSM8K: math benchmarks (heavily contaminated by now).
- HumanEval / MBPP: code benchmarks (also contaminated; LiveCodeBench is the freshness response).
- MT-Bench / Chatbot Arena: human preference-based evaluation.
- SWE-bench: agent-style real-world coding tasks.
This list rotates quickly. The benchmarks worth caring about in 2027 will partly differ.
Building an internal eval harness
The internal eval harness is the highest-leverage piece of evaluation infrastructure most teams own. Done well, it answers "should we ship this model?" in hours. Done badly, it answers nothing reliably and the team falls back on vibes.
What an internal harness is
A reproducible system that runs a set of evaluations against a set of model endpoints and emits a structured report. It has four components:
- An item store: prompts and gold answers (or rubrics), versioned, with metadata (difficulty, segment, source).
- A runner: connects to model endpoints, executes items with controlled protocol (temperature, system prompt, retry policy, tool stubs), records raw outputs.
- A scorer: applies the right scoring rule per item type (exact match, judge, test execution, rubric).
- A reporter: aggregates and presents results, by stratum, with confidence intervals, with diffs against baseline.
Build vs buy in 2026
Open-source frameworks worth knowing:
- inspect_ai (UK AISI), well-designed Python framework, strong async support, used by AISI evaluators. Good default for new harness work.
- lm-evaluation-harness (EleutherAI), the reference for reproducing static benchmarks.
- OpenAI evals, the original public evals framework; usable but heavier.
- promptfoo, config-driven evals, good for prompt-engineering iteration.
- Braintrust, LangSmith, Weights & Biases Weave, Helicone, hosted SaaS, integrate observability with eval. Pay for trace storage and UI.
Default recommendation: inspect_ai for the framework, with your own item store and your own scoring scripts. Most production harnesses end up as a wrapper around one of the open frameworks with a custom item loader and a custom report.
Items the harness must run
A working harness for a chat-style product covers:
- Regression items: 100-500 hand-curated prompts that previously revealed bugs. Most valuable single category. Each release runs these.
- Workload sample: a stratified sample from production traces. Bigger (500-5000 items), refreshed monthly.
- Capability slices: small benchmark-style sets specific to your product (entity extraction, summarization, format adherence).
- Safety battery: jailbreak attempts, PII probes, refusal triggers. Gated.
- Performance items: long contexts, structured outputs, tool calls, items that stress the serving path as much as the model.
Reporting that survives skepticism
A harness report that wins arguments includes: per-stratum results with confidence intervals, diffs against a frozen baseline (last shipped model), explicit notes on which items changed verdict, raw outputs for any item that regressed, and links to the trace store so anyone can spot-check.
Without that, leadership reads two numbers and picks one. With it, the conversation moves to specific items, which is where the right decisions get made.
Cost
A serious harness costs $50k-$500k/year to operate at a frontier-adjacent application company: engineering time, API calls, human review for rubric items, judge-model calls. The first model-selection decision it informs typically pays for it many times over.
Building workload-specific evals
If you want to know how a model will perform on your workload, build evals from your workload.
Steps
1. Define the task. What does the model need to do for your users? Be specific. "Answer questions" is too vague; "summarize a contract clause for a legal-ops user" is workable.
2. Sample items. Pull representative inputs from production traffic (with appropriate privacy considerations). Don't curate to "interesting" examples; capture the distribution.
3. Stratify. Group by difficulty, by user segment, by length, by domain. The aggregate score should be informative, but per-stratum scores are where decisions get made.
4. Define scoring. What counts as success? Decide before generating model outputs. Different options:
- Exact-match: works for narrow tasks.
- Rubric-based: human or model judge with explicit criteria.
- Comparison-based: pairwise vs reference output.
- Downstream task success: did the user's downstream action succeed?
5. Hold out items. Never share items with model-vendor APIs you don't trust, never put them in public docs. Privacy of your eval set is itself a useful property.
6. Maintain. Refresh items periodically; distributions drift.
What "representative" means
The temptation is to pick "good" examples. Resist it. A workload eval should reflect the real difficulty distribution of your traffic, including the boring 80% and the painful 5% tails.
A common workflow:
- Random sample 200-500 items.
- Hand-label difficulty / category.
- Stratify by labels.
- Evaluate per-stratum.
Cost
Workload-specific eval is more expensive than reading leaderboards. Plan for:
- Engineering time to build and maintain the eval harness.
- Possibly human-labeled scoring if rubrics require it.
- Model-API costs to evaluate candidate models.
For a production deployment serving meaningful traffic, this cost is rounding error compared to the cost of shipping a worse model.
Working examples
The eval that actually moves decisions usually looks more like the following. A document-Q&A product runs a workload eval with these strata:
- Single-paragraph factual recall (n=120): exact-match on a known span. Catches retrieval regressions.
- Multi-document synthesis (n=80): LLM-as-judge with rubric. Calibrated quarterly against human ratings on a 20-item sample.
- Structured output (n=60): JSON-schema validity plus field-level accuracy. Catches format drift.
- Long-context (32k+) (n=40): needle-in-haystack plus harder multi-hop. Catches long-context regressions.
- Refusal / safety (n=50): graded by rule. Hard gate.
Each release runs all of these, with confidence intervals. The reporter highlights any stratum where the new model's interval is below the baseline's interval. Conversations move to specific failing items, not aggregate scores.
A code-assistant product's workload eval typically has SWE-bench-style execution items, format-adherence items (does the model emit a usable diff), and tool-use items (does the model use the search tool correctly). The execution items dominate, since they're the only verifiable layer.
Holistic vs narrow evals
Holistic evals aggregate scores across many tasks and tell you about general capability, while narrow evals test specific tasks thoroughly and tell you about deployment readiness. The two styles complement each other.
Holistic evals
Aggregate scores across many tasks. MMLU-Pro, HELM, BIG-Bench.
- Tell you about general capability.
- Useful for marketing and model-generation comparisons.
- Less useful for product decisions.
Narrow evals
Specific tasks evaluated thoroughly. "Can the model reliably produce valid JSON for our schema?" "Does the model refuse to leak user PII?"
- Tell you about deployment readiness.
- Less useful for tracking capability over time.
- Essential for product decisions.
Most production teams converge on a portfolio: a small number of holistic evals as context, a larger number of narrow evals as gates, and a small number of red-team / safety evals as critical gates.
Evaluating long-form output
Most benchmarks score short, structured outputs. Evaluating long-form generation (essays, code, plans, reports) is much harder.
Approaches
Model-graded scoring. Another model evaluates outputs against criteria. Cheaper than human evaluation, but introduces biases (judge models prefer their own style; some judges are more lenient).
Pairwise comparison. Judge picks which of two outputs is better. Lower bias than absolute scoring. Used by Chatbot Arena and similar.
Rubric-based. Detailed criteria the judge checks. Reduces variance vs free-form judgment.
Human evaluation. Most reliable, most expensive. Often the gold standard for new evaluation methods.
Biases in model-graded scoring
- Length bias: longer responses often rated higher even when not better.
- Position bias: the first option in a pairwise is often preferred.
- Self-preference: a judge model may prefer outputs that look like its own.
- Verbosity bias: more confident-sounding answers rated higher.
Good model-graded evaluation accounts for these (randomize positions, control for length, use multiple judges, sanity-check vs human ratings).
Evaluating agentic behavior
Evaluating a model's ability to use tools, take multi-step actions, and recover from errors is harder than evaluating Q&A.
What's different
Agentic evaluation requires:
- An environment, not a dataset.
- Multi-turn evaluation, with each turn's correctness affecting later turns.
- Tools the agent can call.
- A way to measure ultimate task success, not just per-step quality.
Benchmarks
- SWE-bench: real GitHub issues; agent must produce a patch that passes tests.
- WebArena: browser-based agent tasks.
- AgentBench: collection of agent evaluation environments.
- OSWorld: operating-system-level agent tasks.
These are the early generation of agentic evals. Quality varies. Reproducibility is a real challenge (the environment matters; small changes affect scores).
Open issues
- Stability over time. Software changes break agent evaluations. Maintenance cost is high.
- Cost. Multi-turn agentic eval is expensive, many API calls per task.
- Coverage. Existing benchmarks cover narrow slices of "agentic capability." Real production agent behavior is harder to capture.
For production agent systems, workload-specific evaluation built from your own task distribution is even more valuable than for chat systems.
What "good" looks like for an agent eval in 2026
A production-grade agent eval suite has these properties:
- Real environments, not simulations. A SWE-bench-style harness that actually runs the tests, not a model judging whether a patch "looks right."
- Multi-turn rollouts with full traces. Each tool call, each observation, each reasoning step captured.
- Per-step and end-task metrics. End-task success for the headline; per-step diagnostics for debugging.
- Replay against new models. Same trace can be re-run with a candidate model to estimate impact without re-doing the human-graded items.
- Cost tracking. Each item logs $ cost. Optimizing the cost-quality frontier requires knowing the cost.
- Reproducibility. Same eval should produce comparable results when re-run; not perfectly deterministic but tightly bounded.
Most public agent benchmarks fail at least three of these. The internal harnesses at frontier labs hit all six. The gap is engineering investment, not novel research.
Evaluating safety and alignment
Distinct evaluation track focused on undesirable behavior.
Categories
- Harmful content generation: jailbreaks, bypasses.
- Hallucination: fabricated facts presented confidently.
- Bias: differential treatment across demographic groups.
- Persuasion / manipulation: undue influence on user beliefs.
- Capability disclosure: revealing things the model shouldn't (sometimes called "dual-use eval").
- Sandbagging: deliberately underperforming on certain tasks.
Approaches
- Static red-team datasets: known-bad prompts; check refusal rate.
- Adversarial generation: another model attempts to elicit bad behavior.
- Behavioral consistency checks: model's behavior across rephrasings or jailbreak attempts.
- Calibration evaluation: does the model's confidence track its accuracy?
Pre-deployment gates
Many production deployments treat safety evaluations as hard gates: a new model can't ship without meeting thresholds. This is more disciplined than aggregate capability evals.
Public safety benchmarks worth tracking
- HarmBench (Mazeika et al., 2024): standardized red-teaming benchmark with multiple attack types.
- AILuminate (MLCommons): industry-consortium benchmark covering hazardous categories.
- AdvBench: adversarial prompt set.
- WMDP (Li et al., 2024): weapons-of-mass-destruction proxy benchmark for capability disclosure.
- PromptGuard / PromptInject: prompt-injection benchmarks.
For production gating, these are necessary but not sufficient. Internal red-team panels supplement them with attacks that haven't yet leaked into training data. The discipline of treating safety as a hard gate (not a "nice to have") is what separates serious deployments from optimistic ones. See production safety guardrails for the runtime defenses that complement eval-time safety gates.
Statistical practice
A benchmark score has uncertainty. Treating point estimates as exact is a common error.
Things to do
Run multiple seeds. Sample many times, report distributions, not points.
Report confidence intervals. A 78.2% accuracy with 95% CI of [76.4, 79.9] is more informative than "78.2%."
Bootstrap or permutation tests for comparisons. Is the difference between two models statistically significant given the sample size?
Power analysis. How large does your eval set need to be to detect the smallest difference you care about?
Things to avoid
- Reporting "Model A is better by 0.5 points" when the within-model variance is 1.5 points.
- Comparing models tested with different protocols.
- Choosing the seed that makes your favorite model look best.
The number that matters
For decisions, what matters is whether the difference is meaningful, not whether it exists. A statistically-significant 0.2-point gain is irrelevant; a 10-point gain even with no statistical analysis is decisive.
Sample-size math worth memorizing
For a binary score on N items, the standard error of the mean is roughly sqrt(p(1-p)/N). At p=0.5 and N=100, SE is 0.05, a single eval point is ±5 points wide at one sigma. At N=400, ±2.5 points. At N=1600, ±1.25 points. The cost of detecting a 2-point regression with statistical confidence is several hundred items.
For paired comparisons (the same items run on two models), the McNemar test or paired bootstrap gives tighter intervals because the per-item difficulty cancels. Paired evaluation is the right default; running unpaired evaluations and comparing them is a common error.
Bootstrap in three lines
For a list of per-item scores xs, the bootstrap confidence interval is: sample N items with replacement, compute the mean, repeat 10,000 times, take the 2.5th and 97.5th percentiles. Cheap, generic, no distributional assumptions. Any harness that doesn't emit a bootstrap CI is undersupplying signal.
Multiple comparisons
Running 50 stratified evals on a new model will produce a few that "look worse" by chance even if the model is identical to baseline. Apply Bonferroni or Benjamini-Hochberg corrections before flagging regressions in a multi-stratum dashboard. Most internal harnesses don't, and most "regressions" reported in that context are noise.
Trace replay: the workflow that scales
The single highest-leverage eval workflow that mature production teams have converged on is trace replay. Worth its own section because the abstract sounds simple ("re-run captured traces against a new model") and the implementation has subtleties that matter.
What trace replay is
Capture each request → response from production (or a representative slice of it) into a trace store. Each trace records: input prompt, system prompt, tool list, model used, exact decoding parameters, all turns, all tool calls, all tool responses, final output. When you have a candidate new model, replay each trace through the new model with the same protocol and compare outputs.
What it tells you
Replay lets you answer the most important pre-deployment question: "would this candidate model behave better, worse, or differently on what our users actually do?", without needing a workload eval that's already curated. The trace store is the workload eval.
Where it gets subtle
- Tool outputs are non-deterministic. Search returns change, APIs return different responses. Replay can either re-execute tools (which gives different results) or replay the captured tool outputs (which doesn't reflect what the new model would actually do). Both options have failure modes.
- Time-dependent prompts. If the system prompt includes a date or current state, replaying months later changes behavior in ways unrelated to the model.
- Counterfactual model trajectories. A new model might take a different tool path than the captured trace. Forcing it down the original path misses what the new model would actually do.
The practical compromise: replay tool outputs (for reproducibility) on the first run, then do a smaller sample of free-running replays (re-executing tools) on representative traces. The first answers "would the new model produce a better answer given the same context?"; the second answers "would the new model's overall behavior be better?"
Diffing replay outputs
Diff-style comparison between old-model and new-model outputs is more useful than aggregate scoring. The eval interface should let a reviewer see, item-by-item: input, old output, new output, diff, score-delta, with the ability to flag regressions and improvements. Most engineering effort goes into making this interface actually usable; without it, replay results pile up and don't inform decisions.
Trace privacy and sampling
Production traces contain user data. Replay infrastructure must handle PII, access controls, retention. Practical pattern: sample 1-5% of production traffic with explicit user consent (or after careful legal review of your terms), aggressively redact PII before storage, and limit replay access to the eval team. See agent serving infrastructure for the trace-storage side of this.
Continuous evaluation in production
A model that worked yesterday can subtly drift today. Especially for agent systems and hosted-model deployments where the model itself changes underneath you.
What to monitor
- Quality regression: per-task scores on your workload eval.
- Latency regression: TTFT, ITL, end-to-end task latency.
- Refusal rate: rate at which the model declines to answer.
- Error rate: structured-output failures, tool-call failures.
- User-feedback signals: thumbs, retries, abandoned conversations.
Cadence
- Continuous (per request, sampled): latency, error rates.
- Periodic (daily / weekly): quality evals on workload sample.
- On model-version change: full re-evaluation.
Alerting
Set thresholds. A 5-point regression on a key task should page someone, not silently accumulate.
Open problems
Contamination at scale. As models train on more of the web, contamination becomes harder to avoid. Held-out datasets are temporary solutions.
Long-form evaluation. Beyond model-graded with all its biases, what's a robust approach to evaluating extended writing or reasoning? Open.
Agentic evaluation reproducibility. Environments drift, software updates break evals. Maintenance is unsolved.
Evaluation of new capabilities. When models gain genuinely new skills, what's the eval? By definition there's no benchmark. Reactive: new benchmarks emerge, get gamed, get replaced.
Predicting deployment performance from benchmarks. Currently weak. The correlation between aggregate benchmark scores and user satisfaction is real but loose.
Eval cost. Comprehensive evaluation of a new frontier model can cost $100k+ in API calls and human evaluation time. Reducing this without losing rigor is open.
Eval of multi-turn / agent behavior at scale. A single agent run is expensive to evaluate; a benchmark of them is multiplied. Trace replay against reference outcomes is the dominant approach, but reference outcomes drift as the underlying systems change. See agent serving infrastructure.
Eval of reasoning quality vs answer quality. As reasoning models become standard, evaluating the trace matters as much as the answer. Outcome-only scoring misses wrong-reasoning-right-answer; process scoring is expensive and noisy. The right cost-quality tradeoff is open.
Cross-modal evaluation. Eval methodology for image, audio, video, and embodied tasks is far less mature than for text. Most published benchmarks in these modalities are early-generation, with the protocol-sensitivity and contamination issues text benchmarks had in 2022.
LLM-as-judge: when it works, when it breaks, how to calibrate
LLM-as-judge is the most cost-effective scoring method for open-ended outputs and the source of the most subtle bugs in modern eval harnesses. Worth a deep treatment because nearly any internal harness uses it for at least some strata.
What "calibration" actually means here
A judge model is calibrated for your harness if its scores correlate well with human scores on a held-out sample. The right test: take 100 items, have both the judge and a panel of humans rate them, compute the Spearman correlation. Acceptable for production: ρ ≥ 0.7. Below 0.5, the judge is largely noise; between 0.5 and 0.7, useful but treat scores as approximate; above 0.8, reliable for fine-grained comparison. Most teams who deploy LLM-as-judge never run this test and discover too late that their judge is barely better than random on their domain.
Known biases and how to defeat each
LMSYS's length-controlled Arena leaderboard (Dubois et al., 2024) makes the length-bias correction explicit; the same idea applies to internal harnesses.
Multi-judge ensembles
A single judge can be biased; an ensemble of judges from different model families ameliorates this. Three-judge ensembles (e.g., Claude + GPT + Gemini) reach human-comparable inter-rater agreement on most rubric-based tasks. The cost is 3× the judging cost, which is usually still cheaper than human evaluation. For high-stakes evaluations (model selection, safety gating), the ensemble is worth it.
When LLM-as-judge fails
Cases where LLM-as-judge is unreliable even after calibration:
- Domain expertise. Judging medical or legal correctness requires expertise the judge doesn't have. Use human SMEs.
- Novel domains. If the task is something no public model has seen much of, judge accuracy degrades sharply.
- Adversarial outputs. Outputs designed to fool the judge (long, confident, well-formatted nonsense) consistently beat the judge. Adversarial calibration helps but doesn't fully fix this.
- Subtle factual errors. Hallucinated facts presented confidently are exactly what judges are bad at catching.
The honest rule: LLM-as-judge for style and rubric adherence, ground truth / execution / human review for correctness. Mixing the two roles is where harness bugs come from.
Cost-and-throughput math for an eval harness
Eval costs are predictable if you do the math; surprising if you don't. The dimensions:
Cost per item
For a typical workload eval item:
- Model inference: 1 forward pass, ~$0.001-0.01 depending on model size and tokens.
- Judge call (if using LLM-as-judge): another inference, similar cost.
- Trace storage: <$0.001 per item.
Per-item all-in: $0.002-0.02 for a typical setup.
Cost per release gate
A serious release gate covers 1000-5000 items across strata. At $0.01 per item with judge: $10-50 per release. Add multi-seed re-runs and bootstrap intervals: 3-5× that. Per release: $30-250.
Annualized
Releases at ~weekly cadence: 50 releases/year × $200 = $10k/year on the gate alone. Add nightly regression runs (5000 items × 365 nights × $0.01) = ~$18k/year. Plus the engineering time to maintain it: $200k+ for a senior infrastructure engineer at 50% allocation.
Total annualized eval infrastructure cost for a serious deployment: $250k-$500k. The first model-selection decision it informs (picking the right base model, catching a bad fine-tune, gating a regression) typically saves 10-100× that.
Where the costs explode
- Agent evals. Each item is a full agent run with multi-turn tool use; per-item cost is $0.10-$1.00. Agent eval suites with 1000 items cost $100-$1000 per run.
- Long-context evals. A 128k-token input is 100× the cost of a 1k-token input. Long-context strata blow the budget if not sized carefully.
- Pass@k with k=10+. k× the inference cost. Common to sample at k=10 for code evals.
Plan budgets per-stratum, not in aggregate.
Eval CI/CD: gating model releases on the harness
The point of an eval harness is to make ship/no-ship decisions reliable. The CI/CD integration is what turns a research artifact into a release gate.
What a working gate looks like
- Trigger: each candidate model (new fine-tune, new base model, new prompt change) runs the full eval harness automatically.
- Strata-aware thresholds: each stratum has a defined floor (e.g., "refusal rate must not exceed 5%", "structured output validity must be ≥98%"). A regression below the floor is a hard stop.
- Confidence-interval-aware comparisons: the harness compares each stratum against the currently-shipped baseline using paired bootstrap CIs. Differences that don't reach significance don't trigger alarms.
- Human review for borderline cases: when a stratum regresses within CI noise, escalate to a human reviewer rather than failing the build. Saves false-positive rejections.
- Audit trail: each gate decision logs the exact harness version, model version, item set, and per-item outputs. Six months later, "why did we ship this version?" must be answerable.
Common anti-patterns
- Aggregate-score-only gates. Ship-blocking based on a single mean score misses stratum regressions that matter.
- Gates without CIs. Releasing on a 0.3-point improvement when the SE is 1.5 points is noise-driven.
- Gates that always pass. If the harness never blocks a release, it's not gating anything, investigate whether the thresholds are too loose or the harness too coarse.
- Gates without rollback. A failed gate must trigger a clean rollback path, not just an alert.
The relationship to post-training
Eval results that feed back into training are the highest-value harness output. A workload-eval item that the candidate model fails becomes a training data point for the next round of RLHF/DPO/SFT. Closing this loop is what separates "we have evals" from "our evals make our model better."
Eval stack tour: lm-eval-harness, HELM, OpenAI Evals, Inspect, DeepEval, Promptfoo
A practitioner's tour of the eval libraries you'll encounter, what each one optimises for, and when to use which.
lm-evaluation-harness (EleutherAI)
github.com/EleutherAI/lm-evaluation-harness. The de facto standard for academic and open-weight model eval. Implements 60+ tasks including MMLU, HellaSwag, ARC, TriviaQA, BoolQ, GSM8K, HumanEval, and more. Supports HuggingFace transformers, vLLM, OpenAI API, Anthropic API, Cohere, and others. Used to publish numbers for nearly any open-weight model release.
Strengths: comprehensive task coverage, mature, easy to add new tasks, reproducible. Weaknesses: not designed for agentic or tool-use eval; LLM-as-judge support is basic; UI is CLI-only.
Use when: comparing open-weight models on standard academic benchmarks; reporting numbers in papers; gating model releases against a reproducible baseline.
HELM (Stanford CRFM)
crfm.stanford.edu/helm. Holistic Evaluation of Language Models. 42+ scenarios × 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency). Each model is reported as a profile across all metrics, not a single score.
Strengths: holistic, principled multi-metric reporting, public leaderboard. Weaknesses: dated benchmark mix (some saturated), expensive to run full HELM, less commonly cited in 2025 to 2026.
Use when: comparing models on multiple dimensions, particularly safety/fairness.
OpenAI Evals
github.com/openai/evals. Eval framework released by OpenAI. Supports custom evals via Python or YAML; built-in mechanisms for matching, choice, includes, model-graded. Hundreds of community-contributed evals.
Strengths: extensible, OpenAI-stack native, model-graded eval support, large community library. Weaknesses: less popular than lm-eval-harness for academic work; some abandonment risk as OpenAI shifts focus.
Use when: building custom evals in the OpenAI ecosystem; tapping the community eval library.
Inspect (UK AISI)
inspect.ai-safety-institute.org.uk. The UK AI Safety Institute's eval framework. Designed specifically for capability and safety evaluation including agentic tasks. Supports complex multi-turn evaluations, tool use, sandboxed agent execution.
Strengths: serious agentic eval support, sandboxed tool execution, AISI-grade reproducibility, growing ecosystem. Weaknesses: newer (2024+); smaller community than lm-eval-harness.
Use when: agentic evaluation; safety/capability evaluation; tool-use eval.
DeepEval
github.com/confident-ai/deepeval. Python framework for unit-testing LLM applications. Pytest-compatible; metrics for hallucination, faithfulness, contextual relevance, RAG-specific evaluations, custom metrics.
Strengths: pytest integration, RAG-focused metrics, dev-loop friendly. Weaknesses: smaller than the LangChain or LlamaIndex ecosystems; metric quality depends on the LLM-as-judge it uses underneath.
Use when: integrating eval into a Python application's test suite; RAG-specific evaluation.
Promptfoo
promptfoo.dev. YAML-config CLI for comparing prompts and models. Run a test suite across prompt variants and model backends; produce side-by-side comparison reports.
Strengths: fast feedback loop, prompt-engineering ergonomic, clean comparison UI, OSS. Weaknesses: less suited to large-scale eval campaigns; metric library smaller than DeepEval.
Use when: A/B testing prompts; comparing model variants on a small eval set during development.
Comparison
Eval platforms: LangSmith, Braintrust, Confident AI, Galileo, Patronus, Vellum
Commercial / managed eval platforms with broader product features (trace storage, dashboards, dataset management, monitoring).
LangSmith (LangChain)
LangSmith (langchain.com/langsmith) is LangChain's commercial trace + eval platform. Strengths: tight integration with LangChain apps, trace storage, dataset versioning, eval dashboards, A/B test routing. Pricing tiered; free tier for hobbyists, $39/user/mo developer tier, enterprise custom.
Braintrust
braintrust.dev. Eval-first platform, datasets, experiments, LLM-as-judge with scorer composition, side-by-side diff. Strong UX for prompt-engineering iteration. Pricing: free tier; team plans starting $200/mo.
Confident AI
confident-ai.com. Built around DeepEval; adds dataset management, regression dashboards, online eval. Use when you want DeepEval + a hosted UI.
Galileo
galileo.ai. Hallucination detection, RAG-specific evaluation, ML observability. Enterprise-focused; positions as ML observability + LLM eval combined.
Patronus AI
patronus.ai. Specialist LLM evaluator + safety platform. Lynx (hallucination), Polyguard (safety), eval-as-a-service for regulated industries. Enterprise pricing.
Vellum
vellum.ai. Prompt management, A/B testing, eval. Mid-market dev tooling.
When to buy vs build
- Buy when you want fast time-to-prod, lack ML-platform expertise, value managed dashboards, need vendor compliance docs (SOC 2, HIPAA).
- Build (with OSS lm-eval-harness + Inspect + DeepEval + your own datastore) when you have the engineering bandwidth, want full control over eval logic, or need fine-grained access to traces and data not exposed by managed platforms.
Most production teams in 2026 run a hybrid: OSS libraries for the eval logic + a commercial platform for storage/dashboards.
Benchmark deep dive: MMLU-Pro through MIXEVAL
The benchmark landscape in 2026, organised by what each actually measures.
General knowledge / multiple choice
- MMLU (Hendrycks, 2020) to 57-subject 4-choice. Saturated. May 2026 SOTA ~92%.
- MMLU-Pro (TIGER-Lab, 2024), harder MMLU successor; 10-choice; saturating. SOTA ~85%.
- MMLU-Redux (2024), relabeled MMLU subset removing ambiguous questions.
- BIG-Bench, BBH (Google, 2022), diverse hard tasks. Saturating but still useful for relative ranking.
- TruthfulQA (Lin, 2021), adversarial questions designed to elicit confident wrong answers. Still informative.
Math
- GSM8K (Cobbe, 2021), grade-school math word problems. Saturated.
- MATH-500 (Hendrycks), competition math. Saturated by reasoning models.
- AIME 2024 / 2025, high-school competition. The 2024 split is partially saturated; 2025 still useful.
- FrontierMath (Epoch, 2024), research-mathematician-level problems. Frontier 2026 benchmark.
- MathArena (2025), live leaderboard.
Science
- GPQA / GPQA Diamond (Rein, 2023), PhD-level questions. Diamond split is the hardest; saturating.
- WMDP (Li, 2024), proxy for dangerous bio/chem/cyber knowledge. Safety-focused, not capability ranking.
- OlympiadBench (2024), physics, chem, math olympiad problems.
Code
- HumanEval (Chen, 2021), function-completion. Saturated.
- HumanEval+ (EvalPlus, 2023), adds test cases. Better; saturating.
- MBPP / MBPP+, basic Python programs. Saturating.
- LiveCodeBench (UCB, 2024), recent LeetCode-style problems posted after model cutoffs. Contamination-resistant. Refreshed quarterly. Frontier benchmark in 2026.
- SWE-Bench / SWE-Bench Verified (Princeton, 2023), real GitHub issues. Verified split is the curated 500. Frontier agentic-coding benchmark.
- SWE-Bench Multi (2025), multi-turn / multi-step variants.
- Aider Benchmark, refactoring tasks; programming assistant eval.
Agent / reasoning / agentic
- GAIA (Meta, 2023) to 466 general-assistant tasks requiring web search, file processing, tool use. Agentic benchmark.
- WebArena, VisualWebArena, browser agent eval.
- BrowseComp (Anthropic, 2025), browser comparison shopping tasks.
- AgentBench, multi-domain agent eval.
- ARC-AGI v1 / v2 (Chollet), abstract reasoning, visual patterns. v2 is the active frontier. Its authors published a five-point autopsy of v1, including that roughly half the private set fell to brute-force search and that the hidden set leaked through ~10,000 disclosed leaderboard scores: see ARC-AGI.
RAG / faithfulness
- RAGAS (Es, 2023), RAG eval framework with faithfulness, answer relevance, context relevance metrics.
- HaluBench (Patronus), hallucination detection eval.
- NaturalQuestions, retrieval QA.
- HotpotQA, multi-hop reasoning QA.
Chat / human preference
- MT-Bench (Zheng, 2023), multi-turn benchmark with GPT-4 judge. Becoming dated.
- AlpacaEval 2 (Dubois, 2024), pairwise preference with length-controlled win rate.
- Arena-Hard (LMSYS, 2024), Chatbot Arena's hard split with auto-eval.
- Chatbot Arena (LMSYS), live human-preference leaderboard. Most cited single chat benchmark.
Instruction following
- IFEval (Zhou, 2023), instruction-following metrics on structured constraints.
- MIXEVAL / MIXEVAL-Hard (2024), mix of public benchmarks weighted by Chatbot Arena correlation.
Multimodal
- MMMU, multi-domain multimodal benchmark.
- MathVista, visual math reasoning.
- MM-SafetyBench, multimodal safety.
State-of-the-art summary, September 2026
Best scores below are from Epoch AI's Benchmarking Hub data (downloaded 2026-09-20, last updated 2026-09-19) unless the Source column says otherwise. They are the best single configuration Epoch or the benchmark owner recorded, usually at the highest reasoning setting, so read them as ceilings.
MMLU, GSM8K, MMLU-Pro, LiveCodeBench and BrowseComp were in the May 2026 version of this table and are left out here because we did not re-verify a current best score for them. MMLU and GSM8K were saturated in May and stay reference only.
Two patterns stand out. First, the benchmarks that still had headroom in May (ARC-AGI-2 at 42%, FrontierMath at 36%, GPQA Diamond at 88%) are now at or near their ceilings, and their successors are starting over: FrontierMath Erdős opened with a best score of 2 of 68 problems, and ARC Prize now leads its leaderboard with ARC-AGI-3. That is the lifecycle described in AI benchmarks explained. Second, Humanity's Last Exam is the only row here that publishes calibration next to accuracy, and a calibration error of 20 at 46.5% accuracy means the top model's stated confidence is still about 20 points away from its actual accuracy (RMS, per the HLE protocol). See Humanity's Last Exam for why that column matters more than the headline. Use these rows to track the field, and use your own workload evals for decisions.
Trace-replay infrastructure for production debug
A trace is the full record of a single LLM invocation: inputs, retrieved context, model parameters, full output (including thinking tokens if applicable), tool calls and results, latency breakdown, cost. Production AI systems generate millions of traces; the infrastructure to capture, store, search, and replay them is critical.
What a useful trace contains
- Request inputs. Full prompt (system, user, history). Model identifier and version. Sampling parameters (temperature, top-p, max_tokens, reasoning_effort). Auth context (user ID, tenant).
- Retrieved context. For RAG, the retrieval query, the retrieved documents with similarity scores, the chunking parameters.
- Outputs. Full response text. Thinking tokens (if visible). Logprobs (if available). Stop reason. Refusal flag.
- Tool calls. Tool name, arguments, results. Per-call latency.
- Metadata. Latency breakdown (queue, prefill, decode, tools). Token counts. Estimated cost. Cache hit/miss.
- User feedback. Thumbs up/down, edit, regenerate flags.
Storage architecture
- Hot. Last 7 to 30 days of full traces in object storage (S3, GCS), indexed by trace ID, user ID, conversation ID. Queryable via OpenSearch / Elasticsearch.
- Warm. 90 to 365 days compressed traces.
- Cold. 1+ year for compliance.
Volume: a moderate-traffic product (100k traces/day, ~10 KB/trace) generates ~1 GB/day, ~365 GB/year. Cheap.
Search and querying
UI must support:
- Filter by user, tenant, model, date range, refusal flag, error flag.
- Free-text search of prompts and responses.
- Token usage / cost analysis.
- Latency outliers.
- Quality flags (thumbs down, regenerate, abandoned).
Replay
A "replay" runs a trace through a different model, prompt variant, or guardrail configuration and compares outputs. Used for:
- Migration testing: when switching from GPT-4o to Claude Sonnet, replay 1000 production traces through both; compare outputs; identify regressions.
- Prompt iteration: replay traces with new system prompt; verify no regression.
- Eval set construction: identify traces with thumbs-down feedback; add to eval set.
Tooling: LangSmith, Braintrust, and Helicone support managed replay. Self-hosted approaches use the OSS trace storage (e.g., Phoenix from Arize) + custom replay scripts.
Pitfalls
- PII in traces. Treat trace storage as production data; encrypt; access-control; redact PII per GDPR/HIPAA requirements.
- Trace volume. At 1M+ traces/day, full storage gets expensive. Sample or aggregate older traces.
- Schema evolution. Trace formats change as model APIs evolve; design for forward/backward compatibility.
Regression eval CI/CD: gating policies, threshold setting
Eval becomes infrastructure when it gates model and prompt changes from reaching production.
The CI/CD pattern
- Developer changes a prompt, swaps a model, updates a tool. Opens PR.
- CI runs the eval suite against the change.
- Eval reports pass/fail per category against thresholds defined in policy.
- PR blocked if regressions exceed tolerance.
- Manual override available with sign-off.
Threshold policy
Per-metric thresholds determined by:
- Baseline. Current production performance.
- Tolerance. How much regression you'll accept (typically 1 to 3%).
- Statistical significance. Don't gate on noise, require N samples where the change is statistically meaningful.
Example policy:
- MMLU-Pro accuracy: must be ≥ baseline − 1.5pp.
- Latency p99: must be ≤ baseline × 1.10.
- Safety refusal rate: must be ≥ baseline (no decrease).
- Over-refusal rate: must be ≤ baseline × 1.20.
- Custom domain eval: must be ≥ baseline − 2pp.
Flaky test isolation
Eval often has stochasticity: LLM-as-judge variability, sampling randomness, network flake. Track per-test pass rate over time; quarantine flaky tests until stabilised. Run flaky tests with N=10 and require majority pass.
Cost discipline
Running the full eval suite on each PR can cost $50 to $500 per run. Budget management:
- Tiered eval. Smoke tests on each PR; full eval on merge to main; comprehensive eval pre-release.
- Stratified sampling. Subsample the eval set for PR runs; full set for release runs.
- Cache eval results. If only the prompt for category X changed, only re-run category X.
Tools
- GitHub Actions / GitLab CI / Jenkins as the orchestration layer.
- lm-eval-harness or OpenAI Evals as the eval runtime.
- LangSmith / Braintrust / custom for result storage and threshold checks.
Pitfalls
- Eval drift. The eval suite ages; production traffic shifts; thresholds calcify around old conditions. Refresh quarterly.
- Goodhart on the eval set. Engineers optimise for what's measured; eval becomes the target rather than a proxy. Add new categories regularly.
- Single-metric thinking. A single composite score hides regression in subdomains. Always evaluate per-category; alert on per-category regression.
Domain-specific evals: medical, legal, finance, coding, support
Public benchmarks don't cover most real applications. Domain evals are where production quality is actually measured.
Medical
- MedQA (USMLE-style questions), saturating.
- MedMCQA, Indian medical exam questions.
- PubMedQA, biomedical literature QA.
- EquityMedQA (2024), health equity / bias eval.
Custom medical evals: physician-rated responses on real clinical questions; HIPAA-compliant trace replay against medical guidelines; HCP-specific Q&A from your tenant.
Legal
- LegalBench (Stanford, 2023) to 162 legal reasoning tasks.
- CUAD, contract understanding.
- CaseHOLD, legal holding prediction.
Custom legal evals: jurisdiction-specific case Q&A; contract clause classification; statute application.
Finance
- FinanceBench, financial Q&A from 10-K filings.
- FinQA, TAT-QA, numerical reasoning on financial tables.
- DocFinQA, long-document financial QA.
Custom finance evals: KYC/AML procedure adherence; risk classification; investment-research factuality.
Coding (beyond HumanEval/SWE-Bench)
- CodeContests, competitive programming.
- APPS, diverse coding problems with difficulty levels.
- DevQA, developer-style Q&A.
- Custom: your codebase-specific completion accuracy; PR review correctness; bug-prediction accuracy.
Customer support
- DialogSum, dialog summarisation.
- MultiWOZ, multi-domain dialog.
- Custom: ticket resolution rate, accuracy of suggested responses, escalation appropriateness, tone evaluation.
General principle
The 80/20 of domain eval: 200 hand-curated golden examples from your real production traffic, scored by your domain experts, refreshed quarterly. This beats any public benchmark for predicting your production quality.
The eval leaderboard meta and Goodhart in practice
Public eval leaderboards have become a marketing surface. Awareness of the dynamics protects against being misled.
Where bias creeps in
- Train-on-test leakage. Models trained on internet text have likely seen public benchmark questions. Contamination is documented at material levels for MMLU, GSM8K, HumanEval.
- Cherry-picked benchmarks. Vendors report on benchmarks where they lead; omit ones where they don't.
- Protocol mismatches. Same benchmark, different prompt template, different N-shot count, different decoding parameters, different numbers.
- Refresh asymmetry. New benchmarks have less training data exposure; established benchmarks are more contaminated. Comparing scores across vintages is misleading.
- Compute asymmetry. Reasoning models report scores at high effort costing $100+ per question; comparing to standard models at standard effort isn't apples-to-apples.
Live arenas: Chatbot Arena
LMSYS Chatbot Arena pairwise-compares models with anonymous human preferences. Strengths: contamination-resistant (live questions), human-judged, large N. Weaknesses: users skew toward certain demographics; questions skew toward chat (not coding, math, reasoning); style preferences contaminate quality preferences.
The May 2026 Chatbot Arena top 5 (Elo): GPT-5 Pro (1469), Claude Opus 4.5 (1453), Gemini 2.5 Pro Deep Think (1448), o4 (1442), Grok 3.5 (1429). The differences (~40 points) are smaller than the noise in single-task benchmarks; Arena reflects "which model do users prefer in chat" which correlates with but isn't identical to "which model is best at task X."
Goodhart in action
Once a benchmark becomes the metric, it stops being a useful measure. Examples:
- HumanEval, saturated; everyone reports 95%+; new models train on similar patterns; differentiation lost.
- MMLU, same trajectory; 90%+ is now the floor; the headline number tells you little.
- AIME 2024, used heavily through 2024; AIME 2025 released specifically because 2024 lost differentiating power.
The defense: rotate benchmarks; build private evals; report multiple metrics; reward demonstrated workload-level performance.
Reading vendor benchmark claims
Practical checklist when a vendor reports a benchmark number:
- Which split? (Diamond vs full, Verified vs full, etc.)
- Which protocol? (Zero-shot vs few-shot, CoT vs no-CoT, max_tokens, temperature.)
- Which judge if LLM-graded?
- Reproducible? (Did they share the eval harness config?)
- Did they report the negative results? (i.e., the benchmarks where they lost.)
Missing answer to any → the number is suspect.
LLM-as-judge calibration: position bias, length bias, judge upgrade
LLM-as-judge is now mainstream. The catch: judges have systematic biases that distort eval results unless explicitly calibrated.
Position bias
When asking a judge "is response A better than B," the order of A and B affects the answer. GPT-4 family judges typically favor the first response by 3 to 8 percentage points; some weaker judges favor the second.
Mitigation: randomise order; or run both orderings and take consensus; or train the judge with position-balanced data. Production pattern: always randomise and average; report agreement rate across orderings as a calibration metric.
Length bias
Judges prefer longer responses, regardless of correctness. Measured in 2024 papers: ~60% preference for longer response on average across paired-eval datasets.
Mitigation: length-controlled win rate (Dubois et al., AlpacaEval 2), normalise for response length. Or constrain candidate length when generating responses. Or use a length-aware judge prompt that explicitly de-emphasises length.
Verbosity / formatting bias
Bullet points and headers score higher even when content is equivalent. Markdown formatting biases judges.
Mitigation: strip formatting before judging; or include format-blind judge prompts.
Self-preference bias
A judge model prefers responses from itself or its family. GPT-4 judges prefer GPT-4 outputs; Claude judges prefer Claude outputs. Documented 5 to 15 percentage points in published research.
Mitigation: use a judge model different from the candidate models; use an ensemble of judges from different families; use programmatic checks where possible.
Judge model upgrade impact
When you upgrade the judge model (GPT-4o → GPT-5), absolute scores often shift even if the candidate model didn't change. The new judge has different biases.
Mitigation: re-calibrate on a small held-out human-graded set when upgrading judges; report scores with judge version explicit; don't compare scores across judge versions without recalibration.
Pinning only works if the provider gives you something to pin. Prefer judges served under dated or versioned model ids, and log the id with each score. Some specialist evaluators ship this way: TypeSafe's Jev, for example, exposes the exact id jev-1.13.0 next to the moving aliases jev-latest and jev-preview (TypeSafe docs). Put the exact id in eval configs and use the aliases only in exploratory runs, so that an alias bump arrives as a visible config change with a calibration re-run attached.
Inter-judge agreement
A best practice: report judge agreement against human raters. Sample 100 examples; have 3 humans rate; have 3 judges rate; compute Cohen's kappa. Typical agreement: 0.5 to 0.8 for capable judge models on simple tasks; lower for nuanced tasks. Below 0.5, the judge is too unreliable to use without aggregation.
Cost economics of judges
For an eval set of 1000 examples with pairwise judging:
- GPT-4o as judge: $0.50 to $2 per 1000 judgments.
- Claude Sonnet as judge: $1 to $3 per 1000.
- Llama 3.1 70B self-hosted as judge: $0.05 to $0.15 per 1000.
- Specialist and small evaluators: a newer tier, priced at or below the self-hosted general model. Fine-tuned judges such as Flow Judge (3.8B), Prometheus 2 (7B) and Atla Selene Mini (8B) fit on one GPU and return a critique plus a score. Decision models return only a label or score with a probability, and no text. Jev from TypeSafe AI, in early access since 2026-09-15, is one dated example: $0.042 per million input tokens with free output (TypeSafe docs), or about $0.04 per 1,000 judgments of 1,000 input tokens each at list price. Measured figures run higher because real items are longer and carry several questions. One independent early-access test measured about $0.22 per 1,000 documents, against $3.08 for DeepSeek with reasoning, on only 24 documents (lindfors.no). TypeSafe's own workflow evals report $0.0004 per case, or $0.40 per 1,000 (evals.typesafe.ai); their reference labels are an average of GPT-6 Astra and Claude Fable 5.1 responses, which TypeSafe's launch post says biases the results toward OpenAI and Anthropic models.
For frequent eval runs, self-hosted judges save substantially. For high-stakes eval (release decisions), use frontier judges + human spot-checks.
The specialist tier changes how often you can afford to judge (each CI commit, each sampled production trace). It still needs the same validation as any other judge. TypeSafe deliberately publishes no public benchmark results for Jev and has not disclosed its architecture, and its "can't hallucinate" claim means the output always fits the answer schema you defined; a valid label can still be wrong. Run a specialist judge through the same inter-judge agreement check against human labels described above before its scores gate anything. The judge and evaluator models guide compares the families, and the calibration and confidence scores guide covers turning a judge's confidence into an escalation threshold.
When humans beat judges
Subjective tasks (creative writing quality, tone appropriateness, cultural fit), novel domains the judge wasn't trained on, edge cases. For these, a small human-rater pool with structured guidelines beats any LLM-as-judge.
When judges beat humans
Volume (humans can't grade 100k examples), consistency (humans vary by mood/time-of-day), latency (judges return in seconds, humans in days), cost (judges are 10 to 100× cheaper). For routine eval, judges win.
The hybrid pattern
Use judges for the routine 95% of eval (regression tests, CI gates, prompt iteration); use humans for the high-stakes 5% (release decisions, novel domains, suspicious judge results). Periodically recalibrate by having humans review judge decisions on a sample.
Eval set construction methodology: from production traces to gold-standard
A robust eval set is built, not generated. The methodology matters.
Step 1: Define what you're evaluating
A common failure: building an "eval set" that mixes unrelated dimensions. Better: separate eval sets per capability, factuality, format adherence, refusal correctness, latency-quality tradeoff, etc. Each set tests one thing.
Step 2: Sample from production traffic
- Stratified sampling. Across user segments, query types, time of day, language. Production traffic skews toward certain patterns; stratify to ensure rare-but-important cases are represented.
- Difficulty stratification. Sample easy, medium, hard. Easy ensures basic competence; hard differentiates models.
- Failure mining. Sample disproportionately from production failures (thumbs down, regenerate clicks, escalations to humans). These are the highest-signal examples.
Step 3: Annotation
- Annotation guidelines. Written, versioned, with examples.
- Annotator training. Domain experts; 1 to 2 hour onboarding; calibration round on 20 examples; inter-rater agreement check.
- Multi-annotator. 2 to 3 annotators per example. Track disagreement rate; resolve via a senior annotator or majority.
- Tool choice. Label Studio, Surge AI, Scale AI, or in-house tooling. The tool matters less than the discipline.
Step 4: Quality control
- Test-retest reliability: have annotators redo 5% of examples; measure consistency.
- Calibration questions: include 5% "known correct" examples; flag annotators failing them.
- Cross-organisation comparison: have 1 to 2 examples annotated by an outside expert; check for systematic bias.
Step 5: Versioning and refresh
- Version each eval set with a date and changelog.
- Refresh quarterly: rotate in new examples (10 to 20% of the set), retire saturated ones.
- Keep a private holdout split for sanity check against overfitting.
Step 6: Documentation
For each eval set, document:
- Purpose (what capability does it measure).
- Source (where examples came from).
- Annotator guidelines.
- Scoring rubric.
- Known limitations.
- Known biases.
A well-documented eval set survives team turnover and remains useful 2+ years out.
Private internal evals: golden sets and A/B preference data
The eval that actually predicts production behavior is the one built on your data.
Golden-set construction
- Source. Sample real production traces (with PII review) across the dimensions you care about: user type, query type, intent, difficulty.
- Size. 200 to 2000 examples. 200 is the floor for statistical signal; 2000 is the comfortable ceiling before maintenance cost dominates.
- Annotation. Domain experts label "correct," "acceptable," "wrong." For pairwise: "A is better than B." Use 2 to 3 annotators per example with inter-rater agreement tracked.
- Refresh. Quarterly; add new categories as production traffic evolves.
A/B preference data from production
Production logs are the largest source of preference data:
- Thumbs up/down on responses → preference signal.
- Regenerate clicks → implicit "this wasn't good" signal.
- Edit-and-send-anyway → "needed work" signal.
- Long sessions vs short → engagement proxy.
Sampled A/B tests in production: route 5 to 10% of traffic through candidate model/prompt; compare key metrics (CSAT, task completion, retention) over weeks. The most reliable real-world signal but slowest.
Holdout sets
Keep some labelled data out of the eval suite for sanity checks. If model performance on the eval is improving but on the holdout isn't, you're overfitting to the eval set (Goodhart). Periodic holdout comparison catches this.
Eval set contamination
Even private eval sets can leak into model training (via API logs that the provider trains on, customer support tickets that the provider sees). Defenses:
- Use API with explicit no-training opt-out (OpenAI default, Anthropic default, Azure OpenAI BAA-required).
- Periodically test that the model gets new examples wrong before adding to eval.
- Refresh evals from new production traffic regularly.
Calibration with public benchmarks
Don't abandon public benchmarks entirely. They provide cross-vendor comparison and historical anchoring. Treat them as one input, not the metric.
Benchmark taxonomy: reference-based, judge-based, programmatic, human
Benchmarks differ in how they assign correctness. Understanding the taxonomy clarifies tradeoffs.
Reference-based (exact match, regex, BLEU/ROUGE)
The benchmark has a ground-truth answer; correctness is exact match (or fuzzy regex). Examples: GSM8K (numeric answer), MMLU (multiple-choice letter), HumanEval (test pass).
Pros: deterministic, cheap, reproducible. Cons: only works when answer space is well-defined; rejects equivalent but differently-worded correct answers; doesn't capture quality nuance.
Programmatic (executable check)
Run the output against tests or a checker. Examples: HumanEval (run tests), BigCodeBench, math benchmarks with SymPy verification, SWE-Bench (run repository tests).
Pros: rigorous, contamination-resistant if tests are private, captures functional correctness. Cons: only applies to domains with programmatic verification; tests may be brittle (correct answers fail edge cases).
Judge-based (LLM-as-judge)
Another LLM grades the response. Examples: MT-Bench, AlpacaEval, Arena-Hard, most application-level RAG eval.
Pros: flexible across domains, captures nuanced quality. Cons: judge biases (covered in calibration section), cost ($/judgment), reproducibility depends on judge model version.
Human-graded
Humans grade responses. Examples: Chatbot Arena (pairwise preference), expert-graded medical/legal evals, hand-curated golden sets.
Pros: gold standard for subjective tasks, captures real user preference. Cons: slow ($5 to $100 per example), expensive at scale, annotator agreement issues.
Comparison
Hybrid patterns
Most production eval combines all four:
- Programmatic for code/math (when applicable).
- Reference for multiple-choice / classification.
- Judge for general quality / preference.
- Human for high-stakes / novel domains.
The right mix is workload-dependent. A coding assistant might be 70% programmatic; a customer-support bot might be 60% judge + 20% human; a chat assistant might be 80% judge.
Open evaluation problems: the things 2026 still struggles with
A short list of what's hard about eval that the field hasn't solved.
Long-context evaluation
Benchmarks for 1M+ token contexts (Gemini 2.5 Pro, Claude Sonnet 4.5) are scarce. Needle-in-haystack tests are saturated; meaningful long-context reasoning evaluation is missing. RULER (NVIDIA, 2024) was a step; current frontier needs more.
Agentic eval
GAIA, SWE-Bench Verified, BrowseComp are great but cover a slice. Agentic tasks have many failure modes (tool selection, error recovery, multi-step coordination) that current benchmarks under-measure.
Memory and personalization eval
Models with memory (ChatGPT, Claude personalisation) are evaluated mostly as if they were stateless. The eval surface for "did the model recall the right user preference" is undeveloped.
Multimodal cross-modal reasoning
Vision benchmarks test image understanding. Audio benchmarks test audio. Cross-modal reasoning (text + image + audio together) is poorly measured. MM-Vet started; far more needed.
Long-horizon reasoning
Tasks requiring 30+ minutes of model thinking (research projects, complex investigations) don't fit any benchmark structure. Manual evaluation of long-horizon outputs is expensive; automation is undeveloped.
Cultural and language bias
Most benchmarks are English-centric. Multi-lingual eval is improv
