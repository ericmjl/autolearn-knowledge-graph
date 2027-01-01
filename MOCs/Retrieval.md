# Retrieval

How agents find, rank, ground, and keep external evidence: RAG, hybrid search, embeddings and rerankers, sufficiency gates, multi-hop retrieval, and compiled wikis versus per-query RAG. Not agents doing data analysis.

## Sources

### Foundations of RAG and grounding

- [[notes-on-retrieval-augmented-generation-for-knowledge-intensive-nlp-tasks|Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks]]
- [[notes-on-retrieval-augmented-generation-wikipedia|Retrieval-augmented generation (Wikipedia)]]
- [[notes-on-rag-wikipedia|Rag - Wikipedia]]
- [[notes-on-detect-hallucinations-for-rag-based-systems-amazon-web-services|Detect hallucinations for RAG-based systems | Amazon Web Services]]
- [[notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]]
- [[notes-on-retrieval-augmented-generation-with-conflicting-evidence|Retrieval-Augmented Generation with Conflicting Evidence]]

### Hybrid search and ranking

- [[notes-on-why-vector-search-alone-isn-t-enough-hybrid-retrieval-for-rag|Why Vector Search Alone Isn't Enough: Hybrid Retrieval for RAG]]
- [[notes-on-dat-dynamic-alpha-tuning-for-hybrid-retrieval-in-retrieval-augmented-generation|DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation]]
- [[notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]]

### Sufficiency, decomposition, and multi-hop

- [[notes-on-deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context|Deeper insights into retrieval augmented generation: The role of sufficient context]]
- [[notes-on-does-rag-know-when-retrieval-is-wrong-diagnosing-context-compliance-under-knowledge|Does RAG Know When Retrieval Is Wrong? Diagnosing Context Compliance under Knowledge Conflict]]
- [[notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation]]
- [[notes-on-question-decomposition-for-retrieval-augmented-generation|Question Decomposition for Retrieval-Augmented Generation]]
- [[notes-on-multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|Multi-Hop RAG: When Decomposing Questions Beats Retrieving Once · Groundy]]
- [[notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]]

### Compiled wikis versus per-query RAG

- [[notes-on-llm-wiki-pattern-andrej-karpathy|LLM Wiki pattern (Andrej Karpathy)]]
- [[notes-on-llm-wiki-is-not-a-rag-replacement-it-s-a-synthesis-time-decision|LLM Wiki Is Not a RAG Replacement - It's a Synthesis-Time Decision]]
- [[notes-on-llm-wiki-v2-what-breaks-at-scale|LLM Wiki v2: What Breaks at Scale]]
- [[notes-on-llm-wiki-vs-rag-the-karpathy-concept-and-enterprise-reality|LLM Wiki vs RAG: The Karpathy Concept and Enterprise Reality]]
- [[notes-on-llm-wiki-vs-rag-when-does-each-approach-win-learnai|LLM Wiki vs RAG: When Does Each Approach Win? | LearnAI]]
- [[notes-on-github-bradduy-wiki-knowledge-compiler-wiki-knowledge-compiler-turn-your-documents-into-a|GitHub - bradduy/wiki-knowledge-compiler: Wiki Knowledge Compiler: Turn your documents into a personal LLM knowledge base]]
- [[notes-on-llm-wiki-maintenance-drift-contradictions-and-review|LLM Wiki Maintenance: Drift, Contradictions and Review]]
- [[notes-on-rag-knowledge-base-freshness-the-staleness-problem-teams-solve-last-tianpan-co|RAG Knowledge Base Freshness: The Staleness Problem Teams Solve Last - TianPan.co]]

### Agentic and iterative retrieval

- [[notes-on-standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision|Standard RAG vs. Agentic RAG: Moving Retrieval From Pipeline Stage to Runtime Decision]]
- [[notes-on-agentic-rag-needs-a-search-budget-stop-letting-retrieval-loop-forever-hackernoon|Agentic RAG Needs a Search Budget: Stop Letting Retrieval Loop Forever | HackerNoon]]
- [[notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|TASR: Training-Free Adaptive Stopping for Iterative Retrieval]]

### Knowledge poisoning

- [[notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems]]
- [[notes-on-measuring-retrieval-quality-without-vanity-metrics|Measuring Retrieval Quality Without Vanity Metrics]]
- [[notes-on-introducing-tool-retrieval-in-the-gemini-api|Introducing Tool Retrieval in the Gemini API]]
- [[notes-on-benchmark-contamination-detection-n-grams-miss-paraphrases|Benchmark Contamination Detection: N-grams Miss Paraphrases]]
- [[notes-on-shreyansh-singh-kv-cache-compaction-and-compression-from-attention-sinks-to-learned-memory|Shreyansh Singh | KV Cache Compaction and Compression: From Attention Sinks to Learned Memory]]
- [[notes-on-reward-hacking-behavior-can-generalize-across-tasks-lesswrong|Reward hacking behavior can generalize across tasks — LessWrong]]
- [[notes-on-rag-is-read-only-memory|RAG Is Read-Only Memory]]
- [[notes-on-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag-and|Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]]
- [[notes-on-per-query-gating-of-llm-rerankers-for-multi-hop-retrieval|Per-Query Gating of LLM Rerankers for Multi-Hop Retrieval]]
- [[notes-on-where-just-in-time-context-retrieval-silently-breaks-john-young|Where Just-in-Time Context Retrieval Silently Breaks — John Young]]
- [[notes-on-query-adaptive-hybrid-search|Query-Adaptive Hybrid Search]]
- [[notes-on-the-99-success-paradox-when-near-perfect-retrieval-equals-random-selection|The 99% Success Paradox: When Near-Perfect Retrieval Equals Random Selection]]
- [[notes-on-hallucination-detection-nli-self-consistency|Hallucination Detection: NLI, Self-Consistency]]
- [[notes-on-measuring-beyond-accuracy-saturation|Measuring Beyond Accuracy Saturation]]
- [[notes-on-secure-retrieval-augmented-generation-against-poisoning-attacks|Secure Retrieval-Augmented Generation against Poisoning Attacks]]
- [[notes-on-latent-undertow-how-ordinary-typos-break-probes|Latent Undertow: How Ordinary Typos Break Probes]]
- [[notes-on-agentic-rag-retrieval-as-a-tool-call-2026|Agentic RAG: Retrieval as a Tool Call (2026)]]
- [[notes-on-tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but|Tool-Selection Failures and the Readout Bottleneck: Why Your Agent Sees the Right Tool but Picks the Wrong One — and How Codex CLI’s Filtering Stack Closes the Gap]]
- [[notes-on-github-aton-of-data-retrieval-eval-every-re-chunk-quietly-invalidates-part-of-your-rag|GitHub - aton-of-data/retrieval-eval: Every re-chunk quietly invalidates part of your RAG test suite. retrieval-eval tells you which labels are still true, and repairs the ones it can.]]
- [[notes-on-evidentialrag-quantifying-and-mitigating-information-conflict-in-multi-source-retrieval|EvidentialRAG: Quantifying and Mitigating Information Conflict in Multi-Source Retrieval-Augmented Generation via Evidential Deep Learning]]
- [[notes-on-the-map-of-misbelief-tracing-intrinsic-and-extrinsic-hallucinations-through-attention|The Map of Misbelief: Tracing Intrinsic and Extrinsic Hallucinations Through Attention Patterns]]
- [[notes-on-ranking-free-rag-replacing-re-ranking-with-selection-in-rag-for-sensitive-domains|Ranking Free RAG: Replacing Re-ranking with Selection in RAG for Sensitive Domains]]
- [[notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context|Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation]]
- [[notes-on-ragsieve-detecting-knowledge-poisoned-documents-in-rag-without-a-trusted-reference|RAGSieve: Detecting Knowledge-Poisoned Documents in RAG Without a Trusted Reference]]
- [[notes-on-beyond-memory-majority-latent-source-reasoning-for-multi-agent-memory-arbitration|Beyond Memory Majority: Latent-Source Reasoning for Multi-Agent Memory Arbitration]]
- [[notes-on-when-should-i-search-more-adaptive-complex-query-optimization-with-reinforcement-learning|When should I search more: Adaptive Complex Query Optimization with Reinforcement Learning]]
- [[notes-on-the-semantic-illusion-certified-limits-of-embedding-based-hallucination-detection-in-rag|The Semantic Illusion: Certified Limits of Embedding-Based Hallucination Detection in RAG Systems]]
- [[notes-on-the-rag-dedup-step-that-broke-silently-and-flooded-your-top-k-with-near-duplicates|The RAG Dedup Step That Broke Silently and Flooded Your Top-K With Near-Duplicates - TianPan.co]]
- [[notes-on-replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget|Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly]]
- [[notes-on-page-rag-provenance-aware-graph-evidence-promotion-for-fixed-budget-multi-hop-retrieval|PAGE-RAG: Provenance-Aware Graph Evidence Promotion for Fixed-Budget Multi-hop Retrieval-Augmented Generation]]
- [[notes-on-google-researchers-improve-rag-with-sufficient-context-signal|Google Researchers Improve RAG With "Sufficient Context" Signal]]
- [[notes-on-stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co|Stale Retrieval: The Data Quality Problem Your RAG Pipeline Is Hiding - TianPan.co]]
- [[notes-on-memtrace-probing-what-final-accuracy-misses-in-long-term-memory|MemTrace: Probing What Final Accuracy Misses in Long-Term Memory]]
- [[notes-on-how-to-evaluate-your-enterprise-rag-pipeline-the-5-quality-checks-that-diagnose-retrieval|How to Evaluate Your Enterprise RAG Pipeline: The 5 Quality Checks That Diagnose Retrieval, Context, and Generation Failures | 10decoders]]
- [[notes-on-duplicate-vector-search-chunks-deterministic-ids-beat-random-ids-during-ingestion|Duplicate Vector Search Chunks: Deterministic IDs Beat Random IDs During Ingestion]]
- [[notes-on-github-runelabai-linear-probe-transfer-code-verified-metrics-and-pre-registration-records|GitHub - RuneLabAI/linear-probe-transfer: Code, verified metrics, and pre-registration records for "Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer" (RuneLab.ai & Boğaziçi University)]]
- [[notes-on-two-sided-conformal-evidence-sets-for-retrieval-augmented-generation|Two-Sided Conformal Evidence Sets for Retrieval-Augmented Generation]]
- [[notes-on-rag-safety-exploring-knowledge-poisoning-attacks-to-retrieval-augmented-generation|RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation]]
- [[notes-on-embedding-drift-and-stale-vectors-the-silent-rag-pipeline-killer|Embedding Drift and Stale Vectors: The Silent RAG Pipeline Killer]]
- [[notes-on-sufficiency-gated-retrieval-augmented-generation-reducing-hallucination-via-context-5cbdba|Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation]]
- [[notes-on-arc-kv-amortizing-anchor-search-for-reconstruction-based-kv-cache-compaction|ARC-KV: Amortizing Anchor Search for Reconstruction-Based KV Cache Compaction]]
- [[notes-on-regime-conditional-retrieval-theory-and-a-transferable-router-for-two-hop-qa|Regime-Conditional Retrieval: Theory and a Transferable Router for Two-Hop QA]]
- [[notes-on-karpathy-s-llm-wiki-pattern-when-compiled-knowledge-beats-rag|Karpathy's LLM Wiki Pattern: When Compiled Knowledge Beats RAG]]
- [[notes-on-ragvue-a-diagnostic-view-for-explainable-and-automated-evaluation-of-retrieval-augmented|RAGVue: A Diagnostic View for Explainable and Automated Evaluation of Retrieval-Augmented Generation]]
- [[notes-on-gate-generation-on-retrieval-sufficiency-not-model-confidence-agentpatterns-ai|Gate Generation on Retrieval Sufficiency, Not Model Confidence — AgentPatterns.ai]]
- [[notes-on-when-context-bites-detecting-rag-poisoning-via-document-level-attention-collapse|When Context Bites: Detecting RAG Poisoning via Document-Level Attention Collapse]]
- [[notes-on-documentation-freshness-signals-for-ai-retrieval-systems|Documentation Freshness Signals for AI Retrieval Systems]]
- [[notes-on-how-to-evaluate-a-rag-system-retrieval-metrics-generation-metrics-ci-gates|How to Evaluate a RAG System (Retrieval Metrics, Generation Metrics, CI Gates)]]
- [[notes-on-should-an-agent-retrieve-its-tools-or-put-all-500-in-the-prompt|Should an agent retrieve its tools, or put all 500 in the prompt?]]

## Notes

### Grounding

- [[rag-grounds-generation-but-does-not-eliminate-factual-errors|RAG grounds generation but does not eliminate factual errors]]
- [[grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]]
- [[grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]]

### Hybrid search

- [[dynamic-per-query-alpha-beats-fixed-hybrid-weighting|Dynamic per-query alpha beats fixed hybrid weighting]]

### Sufficiency, decomposition, and multi-hop

- [[sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]]
- [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]
- [[set-level-sufficiency-gates-built-from-construction-metadata|Set-level sufficiency gates, built from construction metadata]]
- [[path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]]
- [[decomposition-transfers-to-real-rag-only-with-a-precision-filter|Decomposition transfers to real RAG only with a precision filter]]
- [[decomposition-conditioned-verification-repairs-chunk-level-gating-in-multi-hop-rag|Decomposition-conditioned verification repairs chunk-level gating in multi-hop RAG]]
- [[interleaved-reasoning-and-acting-ground-steps-in-external-sources|Interleaved reasoning and acting ground steps in external sources]]
- [[adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]]

### Compiled wikis

- [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]]
- [[compiled-wikis-beat-per-query-rag-at-moderate-scale|Compiled wikis pay off when recurring synthesis outweighs ingest cost]]
- [[scale-sets-the-wiki-versus-rag-crossover|Scale sets the wiki-versus-RAG crossover]]
- [[retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]]
- [[past-the-synthesis-horizon-wikis-need-corpus-stratification-not-a-bigger-index|Past the Synthesis Horizon, wikis need corpus stratification, not a bigger index]]
- [[a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|A compiled wiki needs a lifecycle or it fills with plausible noise]]
- [[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|An LLM wiki stays current through typed drift checks and risk-scaled review]]
- [[decay-is-per-page-type-and-access-resets-the-clock|Decay is per page type, and access resets the clock]]
- [[query-novelty-is-the-trigger-to-refresh-a-frozen-canary-set|Query novelty is the trigger to refresh a frozen canary set]]

### Iterative retrieval loops

- [[answer-stability-plus-a-calibrated-margin-stops-wasteful-retrieval-loops|Answer stability plus a calibrated margin stops wasteful retrieval loops]]
- [[sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]]
- [[corpus-growth-re-gates-a-fused-retriever|Corpus growth re-gates a fused retriever]]
- [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|Tool retrieval keeps names and descriptions visible while schemas load on demand]]
- [[surface-matching-cannot-certify-a-rewritten-benchmark-prompt|Surface matching cannot certify a rewritten benchmark prompt]]
- [[a-compiled-wiki-stays-current-by-recompiling-the-claims-whose-sources-changed|A compiled wiki stays current by recompiling the claims whose sources changed]]
- [[per-query-gating-spends-the-reranker-only-where-it-earns-coverage|Per-query gating spends the reranker only where it earns coverage]]
- [[content-level-overlap-not-substring-matching-certifies-a-rewritten-benchmark-prompt|Content-level overlap, not substring matching, certifies a rewritten benchmark prompt]]
- [[catalog-pruning-is-necessary-but-retrieval-must-also-fail-loud|Catalog pruning is necessary, but retrieval must also fail loud]]
- [[the-hybrid-weight-lives-in-the-query-embedding-not-in-the-judge|The hybrid weight lives in the query embedding, not in the judge]]
- [[tool-selection-is-a-selectivity-problem-not-a-coverage-problem|Tool selection is a selectivity problem, not a coverage problem]]
- [[role-anchored-debate-over-a-shared-evidence-pool-recovers-omitted-context-under-noisy|Role-anchored debate over a shared evidence pool recovers omitted context under noisy retrieval]]
- [[hierarchical-contamination-detection-catches-semantic-benchmark-leakage-that-token-checks|Hierarchical contamination detection catches semantic benchmark leakage that token checks miss]]
- [[content-anchored-labels-keep-a-golden-set-true-across-re-chunks|Content-anchored labels keep a golden set true across re-chunks]]
- [[lint-keeps-an-agent-kept-wiki-honest-by-separating-defects-from-judgment-calls|Lint keeps an agent-kept wiki honest by separating defects from judgment calls]]
- [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]]
- [[sub-query-budgets-are-retriever-specific-not-fixed|Sub-query budgets are retriever-specific, not fixed]]
- [[embedding-similarity-cannot-certify-rag-hallucination-detection|Embedding similarity cannot certify RAG hallucination detection]]
- [[silent-ingestion-time-dedup-regressions-hide-inside-clean-retrieval-metrics|Silent ingestion-time dedup regressions hide inside clean retrieval metrics]]
- [[a-held-out-partition-inside-a-fixed-benchmark-measures-search-depth-not-design|A held-out partition inside a fixed benchmark measures search depth, not design]]
- [[provenance-aware-graph-promotion-closes-the-connectivity-support-gap|Provenance-aware graph promotion closes the connectivity-support gap]]
- [[freshness-requires-a-pipeline-of-metadata-decay-and-regression-tests|Freshness requires a pipeline of metadata, decay, and regression tests]]
- [[cross-session-memory-decay-is-an-evidence-use-failure|Cross-session memory decay is an evidence-use failure]]
- [[deterministic-vector-ids-and-cardinality-asserts-close-the-ingestion-side-dedup-hole|Deterministic vector IDs and cardinality asserts close the ingestion-side dedup hole]]
- [[distribution-shift-forces-recalibration-of-the-evidence-gates-not-re-labeling|Distribution shift forces recalibration of the evidence gates, not re-labeling]]
- [[surface-text-routing-sends-each-two-hop-query-down-its-own-retrieval-route|Surface-text routing sends each two-hop query down its own retrieval route]]
- [[a-compiled-wiki-absorbs-source-changes-by-ingesting-the-new-version-and-editing-only-the|A compiled wiki absorbs source changes by ingesting the new version and editing only the affected pages]]
- [[exponential-linear-and-step-decay-each-fit-a-different-content-velocity|Exponential, linear, and step decay each fit a different content velocity]]
- [[discovery-stays-honest-when-the-index-rebuilds-only-on-tool-set-change|Discovery stays honest when the index rebuilds only on tool-set change]]
- [[retrieval-time-absence-signals-do-not-make-agents-abstain|Retrieval-time absence signals do not make agents abstain]]
- [[registry-driven-discovery-keeps-a-least-privilege-gateway-s-catalog-current|Registry-driven discovery keeps a least-privilege gateway's catalog current]]
- [[top-k-tool-retrieval-cuts-tokens-but-paraphrase-recall-hinges-on-example-requests|Top-k tool retrieval cuts tokens, but paraphrase recall hinges on example requests]]

## See also

Owned by other maps; listed here because they bear on retrieval.

### Evals and agent quality

- [[notes-on-how-to-evaluate-rag-faithfulness-with-llm-as-a-judge-langfuse|How to evaluate RAG faithfulness with LLM-as-a-judge - Langfuse]]
- [[notes-on-mastering-rag-8-failure-modes-to-evaluate-before-going-to-production-splunk|Mastering RAG: 8 Failure Modes to Evaluate Before Going to Production | Splunk]]
- [[notes-on-monitoring-rag-quality-in-production-rag-eval|Monitoring RAG Quality in Production — RAG Eval]]
- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]
- [[wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]]

### Agent security

- [[notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems]]
- [[notes-on-retrieval-augmented-generation-rag-security-cheat-sheet|Retrieval-Augmented Generation (RAG) Security Cheat Sheet]]
- [[notes-on-semantic-chameleon-corpus-dependent-poisoning-attacks-and-defenses-in-rag-systems|Semantic Chameleon: Corpus-Dependent Poisoning Attacks and Defenses in RAG Systems]]
- [[notes-on-what-is-rag-poisoning-attacks-risks-2026-defenses|What Is RAG Poisoning? Attacks, Risks & 2026 Defenses]]
- [[rag-poisoning-is-a-corpus-attack-not-a-model-failure|RAG poisoning is a corpus attack, not a model failure]]
- [[hybrid-retrieval-is-the-first-line-defense-against-rag-poisoning|Hybrid retrieval is the first-line defense against RAG poisoning]]
- [[grounding-holds-only-when-every-rag-stage-fails-closed|Grounding holds only when every RAG stage fails closed]]
- [[grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]]
- [[grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]]
- [[provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]]

### Context, memory and tools

- [[freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]]
- [[notes-on-llm-knowledge-base-freshness-scoring-metrics-and-framework|LLM Knowledge Base Freshness Scoring: Metrics and Framework]]

## Open questions

-
