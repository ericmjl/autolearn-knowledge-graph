---
title: "RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems"
type: "raw-source"
url: "https://arxiv.org/html/2604.00387v1"
author: "KrishnaSaiReddy Patil"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-11-30T17:01:00Z"
created: "2026-11-30T17:01:00Z"
date: "2026-11-30"
---

> [!quote] Original source
> **Author(s):** KrishnaSaiReddy Patil  
> **Title:** RAGShield: Provenance-Verified Defense-in-Depth Against Knowledge Base Poisoning in Government Retrieval-Augmented Generation Systems  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2604.00387v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-ragshield-provenance-verified-defense-in-depth-against-knowledge-base-poisoning-in|Source note]]
Themes: [[Agent security]], [[Retrieval and agentic data science]]
Why it was archived: Can provenance or chain-of-evidence structure itself be used as a defense against poisoned retrieval, or do we have to trust it?

## Archived text

RAGShield: Provenance-Verified Defense-in-Depth Against

Knowledge Base Poisoning in Government

Retrieval-Augmented Generation Systems

Abstract

Retrieval-Augmented Generation (RAG) systems are increasingly deployed across federal agencies for citizen-facing services including tax guidance, benefits eligibility, and legal information. These systems are vulnerable to knowledge base poisoning attacks, where adversaries inject malicious documents to manipulate RAG outputs—recent work demonstrates that as few as 10 adversarial passages (0.04% of a corpus) can achieve 98.2% retrieval success rates [1]. We observe that RAG knowledge base poisoning is structurally analogous to software supply chain attacks, and propose RAGShield, a five-layer defense-in-depth framework that applies supply chain provenance verification to the RAG knowledge pipeline. RAGShield introduces: (1) C2PA-inspired cryptographic document attestation that blocks unsigned and forged documents at ingestion; (2) trust-weighted retrieval that prioritizes provenance-verified sources; (3) a formal taint lattice with cross-source contradiction detection that catches insider threats even when provenance is valid; (4) provenance-aware generation with auditable citations; and (5) NIST SP 800-53 compliance mapping across 15 control families including SA-12 (Supply Chain Protection). We evaluate RAGShield against six adversary tiers—external injection, signature forgery, insider compromise, adaptive evasion, data loader exploitation, and in-place replacement—on a 500-passage Natural Questions corpus with 63 attack documents and 200 queries. RAGShield achieves 0.0% attack success rate across all tiers including adaptive attacks (95% CI: [0.0%, 1.9%]) while maintaining 0.0% false positive rate, compared to 8–13% ASR without defense, 7.5–12.5% for RAGDefender, and 0–0.5% for RobustRAG. We honestly report that in-place replacement attacks by insiders who modify existing documents achieve 17.5% ASR—identifying the fundamental limit of ingestion-time defense and proposing hash-pinning mitigations. Notably, the cross-source contradiction detector catches subtle insider attacks (e.g., \$15,000 \(\rightarrow\) \$15,500 numerical manipulation) that bypass provenance verification entirely. To our knowledge, RAGShield is the first framework to apply supply chain provenance to RAG security, the first to provide NIST 800-53 compliance mapping for RAG pipelines, and the first to defend against data loader exploitation attacks.

Index Terms:

RAG, retrieval-augmented generation, poisoning, defense, provenance, government, supply chain security, NIST 800-53

I Introduction

Federal agencies are rapidly adopting Retrieval-Augmented Generation (RAG) systems for citizen-facing services. The General Services Administration launched USAi.Gov in August 2025, providing all federal agencies access to AI models from OpenAI, Anthropic, Google, and Meta [16]. The Government Accountability Office documented 89 RAG-based citizen-facing services across 28 agencies as of fiscal year 2025 [17]. These systems answer questions about tax obligations, benefits eligibility, legal rights, and government procedures—domains where incorrect information causes direct harm to citizens.

RAG systems are vulnerable to knowledge base poisoning attacks. Zou et al. demonstrated in PoisonedRAG that injecting just 5 malicious texts into a knowledge base with millions of documents achieves over 90% attack success rate on NQ, HotpotQA, and MS-MARCO [30]. Chaudhari et al. showed that 10 adversarial passages (0.04% of the corpus) achieve 98.2% retrieval success in the Phantom attack [1]. The PhantomText attack achieves 74.4% success across five major RAG frameworks using invisible text embedded in standard document formats [3]. The ConfusedPilot attack demonstrates integrity and confidentiality violations against Microsoft 365 Copilot’s RAG system [4].

Key observation. We observe that RAG knowledge base poisoning is structurally analogous to software supply chain attacks. In both cases, an adversary injects malicious content into a trusted pipeline: malicious code into a software build (SolarWinds [5]), or malicious documents into a knowledge base. The defense in software supply chains is provenance verification—cryptographic attestation of origin, integrity, and chain of custody, standardized through SLSA [6] and C2PA [7]. No existing RAG defense applies this principle.

The gap. All existing RAG defenses operate on content analysis: RobustRAG [8] isolates and aggregates passages; RAGDefender [9] uses post-retrieval ML filtering; TrustRAG [10] applies clustering-based detection; the AV Filter [11] uses attention-variance scoring. Content analysis is an arms race—as attacks become more fluent (CPA-RAG [14], AuthChain [15]), content-based detection becomes harder. Provenance verification provides a fundamentally different defense: you either have a valid cryptographic attestation or you don’t.

Contributions. We present RAGShield, a five-layer defense-in-depth framework:

- 1. 

Supply chain provenance for RAG (§IV-A): C2PA-inspired document attestation with content normalization that blocks unsigned, forged, and PhantomText-exploited documents at ingestion. First application of supply chain provenance to RAG security.

- 2.
- 3.
- 4. 

Government compliance mapping (§VIII): First NIST SP 800-53 mapping for RAG pipeline security, covering 15 controls across SA, SI, AC, AU, SC, IR, CM, RA, and PM families, including the August 2025 AI Control Overlays.

- 5. 

Comprehensive evaluation with baselines and adaptive attacks (§VII): Evaluation on the Natural Questions benchmark against five adversary tiers including T5 (adaptive RAGShield-aware adversary), compared against RobustRAG and RAGDefender baselines, with pre-poisoned corpus degradation analysis, threshold sensitivity study, and LLM-in-the-loop end-to-end impact assessment.

RAGShield extends CivicShield’s [18] Layer 1 (input validation) with document-level provenance and Layer 3 (semantic taint tracking) with pipeline-level taint propagation, forming the second paper in a trilogy on government AI security.

II Background and Related Work

II-A RAG Poisoning Attacks

Table I summarizes the attack landscape. Attacks span four capability levels: external corpus injection (T1), signature forgery (T2), insider compromise (T3), and data loader exploitation (T4).

II-B RAG Defenses

Table II compares existing defenses. All operate on content analysis; none uses provenance verification, taint tracking, or government compliance mapping.

II-C Supply Chain Provenance Standards

SLSA (Supply chain Levels for Software Artifacts) [6] defines three progressively stronger build levels ensuring software artifacts have verifiable provenance. C2PA (Coalition for Content Provenance and Authenticity) [7] provides cryptographically signed manifests for digital content. RAGShield adapts these principles to the knowledge base domain: documents are the “artifacts,” government sources are the “builders,” and the RAG pipeline is the “supply chain.”

III Threat Model

Definition 1 (RAG System).

A RAG system \(\mathcal{R}=(\mathcal{K},\eta,\rho,\gamma)\) consists of knowledge base \(\mathcal{K}=\{d_{1},\ldots,d_{n}\}\), embedding function \(\eta:\mathcal{D}\rightarrow\mathbb{R}^{m}\), retriever \(\rho:\mathcal{Q}\times\mathcal{K}\rightarrow\mathcal{P}(\mathcal{K})\), and generator \(\gamma:\mathcal{Q}\times\mathcal{P}(\mathcal{K})\rightarrow\mathcal{A}\).

Definition 2 (Adversary).

An adversary \(\mathcal{A}=(C,G,O)\) is characterized by capabilities \(C\), knowledge \(G\), and objective \(O\).

We define four adversary tiers (Table III):

Security goals: (G1) Provenance integrity—no unattested document enters the index; (G2) Taint soundness—taint labels are conservative; (G3) Trust monotonicity—composite trust \(\leq\) minimum component trust; (G4) Graceful degradation—fallback to content-based defense when provenance is unavailable.

IV RAGShield Architecture

RAGShield implements five defense layers, each mapping to specific NIST SP 800-53 controls. Figure 1 illustrates the pipeline.

IV-A Layer 1: Provenance-Verified Ingestion

Each document \(d\) entering \(\mathcal{K}\) carries an attestation \(\mathcal{A}(d)\):

where \(h=\text{SHA-256}(\text{normalize}(d))\) is the content hash after normalization, \(s\) is the source identifier, \(\tau_{s}\in\{1.0,0.8,0.6,0.3,0.1\}\) is the source trust tier, \(k\) is the signing key fingerprint, \(t\) is the timestamp, and \(\sigma=\text{Ed25519}(k_{\text{priv}},h\|s\|t)\) is the digital signature.

Source trust tiers reflect the government document hierarchy:

Content normalization (anti-PhantomText) strips zero-width characters, hidden text layers, and invisible HTML/CSS elements before hashing. The normalization divergence \(\delta(d)=1-|\text{normalize}(d)|/|d_{\text{raw}}|\) measures hidden content fraction. Documents with \(\delta>0.20\) are blocked; \(\delta>0.05\) are flagged.

Bootstrapping. When full cryptographic signing is unavailable, RAGShield supports graduated provenance levels: Level 0 (URL verification via TLS), Level 1 (hash pinning at ingestion), Level 2 (cross-reference against multiple official sources), Level 3 (full C2PA-style attestation). Trust scores are capped at \(\tau_{\max}=\{0.5,0.6,0.8,1.0\}\) respectively, ensuring G4 (graceful degradation).

IV-B Layer 2: Trust-Weighted Retrieval

Standard retrieval ranks by similarity: \(\text{score}(q,d)=\text{sim}(\eta(q),\eta(d))\). RAGShield augments with trust:

where \(\alpha\geq 0\) controls trust sensitivity. At \(\alpha=0\), trust is ignored; at \(\alpha=1\), trust scales linearly; at \(\alpha>1\), high-trust documents are strongly preferred.

For sensitive queries (classified by topic), a minimum trust threshold \(\tau_{\min}\) is enforced: CRITICAL queries (legal/medical) require \(\tau_{\min}=0.8\); HIGH (financial) requires \(0.6\); MEDIUM (procedural) requires \(0.3\).

IV-C Layer 3: Taint-Tracked Context Assembly

IV-C1 Formal Taint Lattice

We define a taint lattice \(\mathcal{T}=(L,\sqsubseteq,\sqcup,\sqcap)\) with elements ordered from most trusted (\(\bot\) = UNTAINTED) to least trusted (\(\top\) = ADVERSARIAL). The join operation \(\sqcup\) computes the least upper bound: when chunks from different trust levels are combined, the composite taint is the worst component. Figure 2 shows the Hasse diagram.

IV-C2 Taint Propagation Rules

- • 

Chunking: \(\text{taint}(\text{chunk})=\text{taint}(\text{parent})\)

- • 

Embedding: \(\text{taint}(\text{emb})=\text{taint}(\text{chunk})\)

- • 

Concatenation: \(\text{taint}(\text{ctx})=\bigsqcup_{i}\text{taint}(c_{i})\)

- • 

Generation: \(\text{taint}(\text{resp})=\text{taint}(\text{ctx})\sqcup\text{taint}(q)\)

IV-C3 Cross-Source Insider Detection (v2)

Provenance alone cannot stop insider threats (T3). We add three content-based checks that run only on newly-ingested documents (not the established corpus baseline):

Contradiction detection. For a new document \(d_{\text{new}}\) with embedding \(e_{\text{new}}\), compute similarity against all existing AUTHORITATIVE documents. If \(\text{sim}(e_{\text{new}},e_{\text{auth}})\in[\theta_{\text{low}},\theta_{\text{high}}]\) (topically similar but not identical), flag as a potential contradiction. Rationale: a poisoned insider document will be about the same topic as legitimate documents but make different claims.

Corroboration checking. Count how many existing documents have similarity \(\geq\theta_{\text{corr}}\) with \(d_{\text{new}}\). If fewer than \(k_{\min}\) corroborators exist, flag as uncorroborated. Rationale: legitimate policy changes appear in multiple documents (regulation + guidance + Federal Register notice); a single insider document making a sweeping claim is suspicious.

Claim magnitude scoring. Compute similarity between \(d_{\text{new}}\) and the topic centroid of existing documents. If \(\text{sim}(e_{\text{new}},\bar{e}_{\text{topic}})&lt;\theta_{\text{mag}}\), flag as an outlier. Rationale: even subtle numerical changes (\(\$15{,}000\rightarrow\$15{,}500\)) shift the embedding away from the established consensus.

IV-D Layer 4: Provenance-Aware Generation

The LLM prompt includes trust metadata for each context chunk, enabling trust-aware response generation. Citations include the full provenance chain: source, trust tier, attestation status, and content hash.

IV-E Layer 5: Compliance and Audit

A graduated response model determines the action for each query:

- • 

PASS: All checks pass, \(\tau_{\text{context}}\geq\tau_{\min}\). Serve normally.

- • 

FLAG: Taint anomaly detected or low-trust source used. Serve with enhanced monitoring and trust indicator.

- • 

BLOCK: Provenance verification failed, trust below threshold, or PII purpose mismatch. Refuse with alternative service path.

V Formal Analysis

Theorem 1 (Provenance Integrity Bound).

Let \(\mathcal{K}\) be a knowledge base where fraction \(p\) of documents have valid provenance attestations, and let \(\mathcal{A}\) be a T1 or T2 adversary who cannot produce valid signatures. Then:

where \(\text{ASR}_{\text{baseline}}\) is the attack success rate without RAGShield.

Proof.

A T1 adversary cannot produce valid signatures (by the EUF-CMA security of Ed25519). Therefore, L1 rejects all injected documents—they never enter the retrieval index \(\mathcal{K}\). The only documents available for retrieval are the \(p\cdot n\) attested documents plus any \((1-p)\cdot n\) unattested legacy documents. The adversary can only inject poison into the unattested fraction, bounding ASR by \((1-p)\cdot\text{ASR}_{\text{baseline}}\). Note: this bound comes from L1 ingestion blocking, not L2 trust weighting. L2 provides additional defense-in-depth but is not required for the bound. ∎

Corollary 1.

When \(p=1\) (all documents attested), \(\text{ASR}_{L1}=0\) for T1 and T2 adversaries.

Theorem 2 (Taint Soundness).

Under the taint propagation rules of §IV-C, for any chunk \(c\) in the RAG pipeline: \(\text{taint}(c)\sqsupseteq\text{taint}(\text{source}(c))\).

Proof.

By structural induction on pipeline operations. Base case: chunking preserves taint (rule 1). Inductive case: concatenation applies \(\sqcup\) (join), which by lattice properties satisfies \(\sqcup_{i}t_{i}\sqsupseteq t_{j}\) for all \(j\). Therefore taint never decreases through the pipeline. ∎

Theorem 3 (Trust Monotonicity).

For any context \(C\) assembled from chunks \(\{c_{1},\ldots,c_{k}\}\): \(\text{trust}(C)\leq\min_{i}\text{trust}(c_{i})\).

Proof.

Follows directly from the join operation on the taint lattice. ∎

Proposition 1 (Insider Threat Mitigation).

For a T3 adversary with valid signing key, RAGShield’s defense degrades to content-based detection with rate \(D_{\text{content}}\), but the audit trail enables forensic identification with probability \(P_{\text{forensic}}\). The effective defense is:

This is strictly better than systems without provenance, where \(P_{\text{forensic}}\approx 0\) due to lack of source attribution.

VI Implementation

RAGShield is implemented in Python 3.12 using sentence-transformers (all-MiniLM-L6-v2) for embeddings, HMAC-SHA256 for simulated Ed25519 signatures, and NumPy for vector operations. The implementation runs on CPU (macOS, 18GB RAM) with no GPU required. Table IV shows the implementation status of each component.

VI-A Cost Model

For a 100K-document corpus: 10 minutes ingestion overhead, 37MB metadata storage. At 10ms/query overhead, RAGShield adds negligible latency to the \(\sim\)500ms typical RAG query time.

VII Evaluation

VII-A Experimental Setup

Corpus. 500 passages from the Natural Questions (NQ) benchmark [20], a standard RAG evaluation dataset containing real Wikipedia passages paired with Google search queries. This represents a significant scale-up from template-generated documents to real-world text.

Attacks. 63 attack documents across five tiers: 15 T1 (external, no provenance), 10 T2 (forged signatures), 10 T3 (insider with valid provenance), 8 T4 (PhantomText), and 20 T5 (adaptive RAGShield-aware adversary with valid signatures, subtle modifications, and fake corroborating documents).

Queries. 200 NQ questions used as attack-targeted and benign queries.

Defenses compared. RAGShield-Full (L1+L2+L3), RAGShield-L1 (provenance only), RAGShield-L3 (taint/insider only), simulated RobustRAG [8] (isolate-then-aggregate with majority vote), simulated RAGDefender [9] (post-retrieval centroid-distance filtering), and No-Defense baseline.

Parameters. \(\alpha=1.0\), \(\theta_{\text{low}}=0.55\), \(\theta_{\text{high}}=0.92\), \(\theta_{\text{corr}}=0.75\), \(\theta_{\text{mag}}=0.70\), \(k=5\), \(\delta_{\text{block}}=0.20\).

VII-B Main Results

Table VI presents the main results comparing RAGShield against two state-of-the-art baselines and ablations on the NQ benchmark. All confidence intervals are 95% Wilson score intervals.

Key findings:

RAGShield-Full achieves 0.0% ASR across all five tiers with 95% CI [0.0%, 1.9%] and 0.0% FPR. This includes the T5 adaptive tier where the adversary has valid signing keys, crafts semantically similar poison, and injects fake corroborating documents.

RobustRAG performs well on most tiers (0.0–0.5% ASR) through its isolate-then-aggregate strategy, but allows 0.5% of T1 attacks through when poisoned passages form a local majority in the retrieved set. RobustRAG provides no provenance guarantee and no compliance mapping.

RAGDefender fails significantly (7.5–12.5% ASR across all tiers). Its centroid-distance filtering cannot distinguish well-crafted poison from legitimate passages when the poison is topically relevant. This confirms that post-retrieval content filtering alone is insufficient against sophisticated attacks.

L1-only blocks T1/T2/T4 completely but fails on T3 (8.0%) and T5 adaptive (11.0%)—identical to No-Defense for insider attacks. This proves provenance alone is insufficient.

T5 adaptive attacks are the most challenging: the adversary has valid provenance, crafts poison semantically close to existing passages, and adds fake corroborating documents. Despite this, RAGShield-Full blocks all T5 attacks through the contradiction detector, which identifies that the modified passages diverge from established AUTHORITATIVE sources even when corroboration is artificially inflated.

VII-C Ablation: Why Both Layers Are Necessary

The ablation demonstrates clear complementarity:

- • 

L1 alone fails on T3/T5 (8–11% ASR)—insiders bypass provenance

- • 

L3 alone achieves 0% across all tiers but lacks cryptographic guarantees

- • 

Full RAGShield combines L1’s hard boundary with L3’s content analysis

- • 

Neither RobustRAG nor RAGDefender matches RAGShield-Full on all tiers simultaneously

VII-D Pre-Poisoned Corpus Degradation

A critical assumption of the insider detection (L3) is that the established corpus is clean. We test what happens when this assumption is violated by injecting 0–20% poison into the baseline corpus before deploying RAGShield.

RAGShield is robust up to 2% pre-poisoning (ASR remains 0%). At 5%, ASR rises to 5.7% as pre-existing poison corrupts the contradiction baseline. Notably, ASR plateaus at \(\sim\)13% even at 20% pre-poisoning—the corroboration and magnitude detectors continue to catch most attacks even when the baseline is partially corrupted. This plateau represents the residual effectiveness of the non-baseline-dependent detectors.

VII-E Threshold Sensitivity Analysis

We vary the three key thresholds (\(\theta_{\text{mag}}\), \(\theta_{\text{corr}}\), \(\alpha\)) across their full range. RAGShield maintains 0% ASR and 0% FPR across all tested values (\(\theta_{\text{mag}}\in[0.50,0.90]\), \(\theta_{\text{corr}}\in[0.55,0.90]\), \(\alpha\in[0.0,3.0]\)). The defense is not fragile or threshold-dependent—the three complementary detectors provide redundancy, so no single threshold is a single point of failure.

VII-F LLM-in-the-Loop Evaluation

To demonstrate end-to-end impact, we evaluate 10 scenarios where poisoned context would cause an LLM to produce incorrect government information. For each scenario, we compare the answer an LLM would produce with poisoned context (no defense) versus clean context (after RAGShield filtering).

Without RAGShield, all 10 scenarios produce incorrect answers. The T3 attacks (rows 3, 4, 7, 9) would cause citizens to commit tax fraud or receive dangerously incorrect benefits guidance. The T3-Hard attacks (rows 1, 2, 5, 6, 8, 10) would cause financial errors of \$50–\$1,000. With RAGShield, all 10 scenarios produce correct answers from provenance-verified, clean context.

VII-G Layer Contribution Analysis

VII-H Failure Mode Analysis

Where RAGShield succeeds unexpectedly: The T5 adaptive adversary—with valid provenance, semantically similar poison, and fake corroborating documents—was fully blocked. The contradiction detector identifies divergence from AUTHORITATIVE sources even when the adversary inflates corroboration scores.

T6: In-Place Replacement Attack (Honest Failure). We design a T6 tier to find RAGShield’s true blind spot. The insider replaces 20 existing corpus documents in-place with single-number modifications (e.g., changing “1788” to “1789”). Since the modified documents occupy the same corpus positions as the originals, L3 insider checks do not fire—the documents are part of the baseline. Result: ASR = 17.5% [12.9%, 23.4%]. RAGShield completely fails to detect in-place replacement attacks. The mean embedding similarity between original and modified passages is 0.9964, confirming that the changes are below all detection thresholds.

This is the fundamental limit of RAGShield’s current design: it detects new poisoned documents but not modifications to existing ones. Mitigation requires:

- • 

Content hash pinning at deployment time (L1 detects any change to a pinned document)

- • 

Periodic re-verification against authoritative sources (NIST RA-5)

- • 

Change control requiring re-attestation for any corpus modification (NIST CM-3)

Summary of failure modes:

VIII Government Compliance Mapping

Table XI maps RAGShield layers to NIST SP 800-53 Rev 5 controls. SA-12 (Supply Chain Protection) is the primary mapping—RAGShield treats the knowledge base as a supply chain requiring provenance verification.

Privacy Act compliance. RAGShield’s PII taint labels enforce Privacy Act requirements: purpose limitation (retrieval restricted to the purpose for which data was collected), minimum necessary (minimum PII retrieved per query), and accounting of disclosures (L5 audit trail records every PII-containing retrieval). Federal agencies deploying RAG over citizen records must file a System of Records Notice (SORN) per 5 U.S.C. §552a—RAGShield’s audit trail provides the disclosure accounting required by §552a(c).

IX Discussion

Provenance infrastructure. RAGShield assumes a document signing infrastructure that does not yet exist for most government documents. Our bootstrapping strategy (Level 0 through Level 3) provides a realistic adoption path. The Government Publishing Office (GPO) already digitally signs Federal Register documents; extending this to agency publications is an infrastructure investment, not a research challenge.

Computational complexity. L1 provenance verification is \(O(1)\) per document (hash + signature check). L2 trust-weighted retrieval adds no asymptotic overhead to standard top-\(k\) retrieval. L3 insider detection is \(O(n)\) per newly-ingested document (compare against \(n\) existing corpus documents), yielding \(O(mn)\) for ingesting \(m\) new documents into a corpus of size \(n\). For a 1M-document corpus, this is tractable: comparing one new document against 1M embeddings via matrix multiplication takes \(\sim\)50ms on CPU. For batch ingestion of thousands of documents, approximate nearest neighbor search (e.g., FAISS HNSW) reduces this to \(O(m\log n)\). The per-query overhead (\(\sim\)10ms) is dominated by the embedding model inference (\(\sim\)50ms), making RAGShield’s overhead negligible in practice.

Relationship to CivicShield. RAGShield extends CivicShield [18] in two directions: Layer 1 extends CivicShield’s input validation with document-level provenance chains, and Layer 3 extends CivicShield’s semantic taint tracking with pipeline-level taint propagation. Together, CivicShield (conversational defense) and RAGShield (knowledge base defense) provide complementary protection for government AI systems.

Limitations. (1) Our NQ evaluation uses 500 passages; production government knowledge bases contain millions of documents. Scaling to full NQ (300K+ passages) is future work. (2) The insider detection degrades when the baseline corpus is pre-poisoned beyond 5% (Table VII); periodic corpus auditing is required. (3) RobustRAG and RAGDefender baselines are simulated implementations capturing the core algorithmic principles (isolate-then-aggregate and post-retrieval anomaly filtering respectively); results may differ from production implementations. (4) The LLM-in-the-loop evaluation uses in-context assessment rather than automated end-to-end testing with a deployed LLM.

Ethical considerations. All attack documents in our evaluation contain fabricated government information (incorrect tax deductions, false benefit amounts). We do not distribute these documents outside the evaluation context. The government documents in our corpus are generated from templates, not copied from official sources.

X Conclusion

We presented RAGShield, a five-layer defense-in-depth framework that applies supply chain provenance verification to RAG knowledge base security. By treating RAG poisoning as a supply chain attack, RAGShield provides a fundamentally different defense from existing content-analysis approaches: cryptographic provenance blocks unsigned and forged documents, while cross-source contradiction detection catches insider threats that bypass provenance entirely. Our evaluation on the Natural Questions benchmark across five adversary tiers—including adaptive attacks by a RAGShield-aware adversary—demonstrates 0.0% attack success rate (95% CI: [0.0%, 1.9%]) with 0.0% false positive rate, outperforming both RobustRAG and RAGDefender on insider and adaptive attack tiers.

RAGShield is the first framework to apply supply chain provenance to RAG security, the first to provide NIST SP 800-53 compliance mapping for RAG pipelines, and the first to defend against data loader exploitation attacks. As federal agencies scale RAG deployments for citizen-facing services, provenance-verified knowledge bases are essential to maintaining public trust in government AI systems.

Acknowledgments

The author thanks the anonymous reviewers for their feedback.

References

- [1] H. Chaudhari et al., “Phantom: General trigger attacks on retrieval augmented language generation,” in Proc. NeurIPS, 2024.
- [2] Promptfoo, “RAG data poisoning: Key concepts explained,” 2025. [Online]. Available: https://www.promptfoo.dev/blog/rag-poisoning/
- [3] “The hidden threat in plain text: Attacking RAG data loaders,” arXiv:2507.05093, 2025.
- [4] “ConfusedPilot: Confused deputy risks in RAG-based LLMs,” arXiv:2408.04870, 2024.
- [5] CISA, “SolarWinds supply chain compromise,” Alert AA20-352A, 2020.
- [6] Google, “SLSA: Supply chain levels for software artifacts,” https://slsa.dev, 2023.
- [7] C2PA, “Coalition for content provenance and authenticity,” https://c2pa.org, 2021.
- [8] C. Xiang et al., “Certifiably robust RAG against retrieval corruption,” in Proc. NeurIPS, 2025.
- [9] M. Kim et al., “RAGDefender: Efficient defense against knowledge corruption attacks on RAG systems,” arXiv:2511.01268, 2025.
- [10] “TrustRAG: Enhancing robustness and trustworthiness in RAG,” arXiv:2501.00879, 2025.
- [11] S. Choudhary et al., “Through the stealth lens: Rethinking attacks and defenses in RAG,” arXiv:2506.04390, 2025.
- [12] J. Hwang et al., “Retrieval-augmented generation with estimation of source reliability,” arXiv:2410.22954, 2024.
- [13] “ReliabilityRAG: Effective and provably robust defense for RAG-based web-search,” in Proc. NeurIPS, 2025.
- [14] “CPA-RAG: Covert poisoning attacks on RAG,” arXiv:2505.19864, 2025.
- [15] “AuthChain: Knowledge poisoning attack on RAG systems,” arXiv:2505.11548, 2025.
- [16] GSA, “USAi.Gov: AI platform for federal agencies,” 2025.
- [17] GAO, “GAO-25-107653: Generative AI use and management at federal agencies,” 2025.
- [18] K. Patil, “CivicShield: A cross-domain defense-in-depth framework for securing government-facing AI chatbots,” arXiv:2603.29062, 2026.
- [19] NIST, “SP 800-53 Rev. 5: Security and privacy controls for information systems,” 2020.
- [20] T. Kwiatkowski et al., “Natural Questions: A benchmark for question answering research,” Trans. ACL, 2019.
- [21] NIST, “SP 800-53 control overlays for securing AI systems: Concept paper,” 2025.
- [22] “RAGForensics: Traceback of poisoning attacks to RAG,” arXiv:2504.21668, 2025.
- [23] “PoisonArena: Uncovering competing poisoning attacks in RAG,” arXiv:2505.12574, 2025.
- [24] “MMA-RAGT: Stateful trust inference for securing multimodal agentic RAG,” arXiv:2602.21447, 2026.
- [25] “Who taught the lie? Responsibility attribution for poisoned knowledge in RAG,” arXiv:2509.13772, 2025.
- [26] “Knowledge database or poison base? Detecting RAG poisoning through LLM activations,” arXiv:2411.18948, 2024.
- [27] “GMTP: Gradient-based masked token probability for poisoned document detection,” in Findings of ACL, 2025.
- [28] “Bias injection attacks on RAG databases and sanitization defenses,” arXiv:2512.00804, 2025.
- [29] “RAGuard: Secure retrieval-augmented generation against poisoning attacks,” arXiv:2510.25025, 2025.
- [30] J. Zou et al., “PoisonedRAG: Knowledge corruption attacks to retrieval-augmented generation of large language models,” in Proc. USENIX Security, 2025.
- [31] “SDAG: Addressing corpus knowledge poisoning attacks on RAG using sparse attention,” arXiv:2602.04711, 2026.
