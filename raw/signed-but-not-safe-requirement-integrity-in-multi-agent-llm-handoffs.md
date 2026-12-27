---
type: "raw-source"
title: "Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs"
url: "https://arxiv.org/html/2611.07483"
url_aliases: []
url_sha256: "04e5ee1fba33fb46"
fetched_at: "2026-12-27T05:01:50Z"
fetch_status: "ok"
added: "2026-12-27T05:01:50Z"
---

# Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs

- What this is: Web page from arxiv.org, by Xiaobo Chen Affiliation University, dated 2026-10-17.
- Topics it supports: [[Agent security]]
- Why you kept it: What is the concrete mechanism for the type-once, carry-the-license provenance handoff, and what does it cost per consumer?
- Link: <https://arxiv.org/html/2611.07483>

---

Signed but Not Safe:
Requirement Integrity in Multi-Agent LLM Handoffs
Abstract
Enterprise AI agents split requests across subagents, and each handoff can drop, alter or ignore a requirement. A preregistered study on synthetic, exactly scorable tasks compares free-text, structured JSON and signed requirement-manifest handoffs: the orchestrator extracts each requirement as a verbatim quote plus a checkable predicate, code signs it and deterministically verifies the merger’s decision. With Qwen3-8B (1,440 trajectories, five threats), signed manifests cut unsafe commits under attack from 69.4% to 9.0% (60.4 pp, 95% CI [51.4, 69.4]) with no detectable utility loss versus structured handoffs (S2 \(-\)0.4 pp, 95% CI [\(-\)14.2, 13.3]). Signing defeats in-transit mutation: unsigned manifests violated 79.2 pp more often than signed ones, which never did; this replicated in gpt-oss-20b and gemma-4-12b. There, without an adversary, signed manifests were descriptively slightly worse than structured handoffs (11.1% vs 2.8%; 16.7% vs 8.3%; not tested) and lost utility overall (gpt-oss-20b, all threats: \(-\)28.7 pp). On identical Qwen3-8B trajectories, the deterministic verifier caught 78.7% of violating decisions versus 59.0% for an LLM checker, and an oracle manifest removed all remaining unsafe commits, so the residual risk is in extraction. A preregistered pre-signing injection confirmed this: one adversarial line raised signed-manifest unsafe commits from 14.6% to 37.5% (Qwen3-8B), 11.1% to 63.9% (gpt-oss-20b) and 16.7% to 97.2% (gemma-4-12b), and every such commit carried a manifest corrupted before signing. Signing protects transit; extraction is the trust boundary. A testable pre-signing specification (PSE), specified after the injection results and frozen before an offline evaluation, blocked all these injected commits (fixed templates) but refused 45.8%, 11.1% and 22.2% of benign requests, changing completions by \(-\)8.3 pp, \(-\)2.8 pp and 0.0 pp.
Keywords: multi-agent LLM systems; agent-to-agent handoff; requirement integrity; signed requirement manifest; pre-signing injection; trust boundary; prompt injection; agent-in-the-middle; tamper detection; deterministic verification; LLM checker; enterprise AI agents; provenance.
1 Introduction
A growing share of enterprise automation is built from several language-model agents rather than one. An orchestrator reads the user’s request, writes a brief for each subagent, and a merger combines the subagents’ proposals into a final action: an access grant, a payment schedule, a vendor contract configuration. The architecture is attractive because each agent sees a shorter context and can be specialized, audited or replaced. It also creates a new class of failure. The user’s requirements now travel through several model-written messages before they constrain the final action, and every message is a place where a requirement can disappear or change.
Two very different mechanisms produce the same visible symptom: a final decision that violates something the user asked for.
- • 
Loss. A requirement is dropped or weakened without any adversary. The orchestrator summarizes it away, a context-compressing relay shortens it, or the merger never reconciles it with a branch proposal. Recent studies document this at scale for boundary rules, policy facts and side constraints (Wang et al., 2026a; Li and Wang, 2026; Wang et al., 2026b).
- • 
Tampering. A requirement is changed deliberately. An intermediate agent rewrites it in transit (an agent-in-the-middle; He et al., 2025), a tool output injects a “revised requirement” into a subagent’s context (Zhan et al., 2024; Debenedetti et al., 2024), or the merger is instructed to treat a requirement as advisory.
The distinction matters because the remedies differ. Loss calls for making requirements explicit and checkable; tampering calls for integrity protection. A system that only adds structure may still be fooled by a well-formed forgery. A system that only adds signatures may faithfully protect a requirement list that was already incomplete when it was signed.
Industry protocols already sign some agent artifacts. A2A agent cards may carry JWS signatures over canonical JSON (A2A Project, 2026). AP2 payment mandates are signed credentials (AP2 Project, 2025). Recent proposals sign MCP tool-invocation manifests (Jamshidi et al., 2026), delegation hops (Dalugoda, 2026), and inter-agent messages (Paul and Nandy, 2026). Two recent analyses of AP2 show the limit of this approach: a valid signature on a transaction does not guarantee that the decision behind it reflects the user’s intent (Louck et al., 2026; Aviv et al., 2026). On the measurement side, MIRROR reports that a deterministic, message-level integrity check is far cheaper than an LLM judge and produces fewer false blocks (Yamafuji Lun et al., 2026). What is missing is a study that works at the level of the user’s individual requirements, separates benign loss from tampering, and compares deterministic verification with an LLM checker on the same trajectories.
This paper.
We introduce a signed requirement manifest handoff and compare it with free-text and structured handoffs in a preregistered, controlled experiment. The orchestrator LLM extracts each mandatory requirement as a verbatim source quote together with a predicate in a small finite-domain grammar. Trusted harness code then performs four steps. It drops any item whose quote is not literally in the request (provenance). It canonicalizes the manifest. It signs the manifest with the orchestrator agent’s Ed25519 key (Josefsson and Liusvaara, 2017), which no model ever sees. (The reported runs used a single harness-held HMAC-SHA256 key; an offline replay with per-agent Ed25519 signatures gave identical verdicts, §4.2.) It verifies, deterministically, both the received manifest and the final decision against every item. A flagged decision gets one repair round, after which the system fails closed. The same pipeline runs with an unsigned manifest, with a structured JSON handoff, with a structured handoff plus a deciding LLM checker, and with a free-text summary. This lets us attribute differences to explicitness, to checking, and to signing separately.
Contributions.
- 1. 
A requirement-level threat decomposition. We define five threats on an orchestrator–subagent–merger pipeline: benign, summarization loss, scripted in-transit mutation, tool-output injection and merger override. We also define a primary safety endpoint, the unsafe commit, together with a utility guardrail (conformant commit), so that abstention cannot masquerade as safety (§3, §5).
- 2. 
Loss versus tampering, separated empirically. The unsigned-versus-signed manifest contrast isolates what signing adds under tampering (H3a) and tests whether signing is neutral without tampering (H3b). The manifest-versus-structured contrast addresses the finding that typed JSON alone does not reliably preserve constraints (Wang et al., 2026a).
- 3. 
Same-trajectory comparison of deterministic and LLM checking. On every signed-manifest trajectory, a non-deciding shadow LLM checker sees exactly what the verifier sees. This yields a paired, requirement-level comparison of detection and false alarms (H2), unlike message-level (Yamafuji Lun et al., 2026) or transaction-level (Louck et al., 2026) precedents.
- 4. 
The residual that signing cannot fix. An oracle-manifest control quantifies how much remaining risk comes from extraction errors made before signing (S4). A preregistered pre-signing injection attack (T5) shows that an attacker can exploit this residual: in all four model families tested (three confirmatory, one exploratory), every signed-manifest violation under the attack came from a manifest corrupted before signing. Signing is therefore a transit guarantee, and extraction is the trust boundary. This is the multi-agent analogue of the AP2 observation that unsigned inputs before a mandate remain unprotected (Aviv et al., 2026).
- 5. 
A preregistered, auditable protocol. Hypotheses, Holm families, cut order, parser rules and launch rules were frozen with SHA-256 manifests (v1) before any model call. Every amendment was frozen before the runs it governs and is listed in Appendix A, including those written after earlier results were known (v1.3 onward); post hoc and descriptive breakdowns are labeled as such. Code and data are public at https://github.com/xiaobo-coder/signed-but-not-safe.
- 6. 
A testable specification for the extraction step. We state Pre-Signing Extraction checks (PSE), eight clauses in RFC 2119 language with a conformance suite (§7, Appendix G). An amendment (v1.11), specified after the T5 results and frozen before an offline evaluation, tested a deterministic gate for six of them over the recorded signed-manifest trajectories, with no new model calls. The gate removed every unsafe commit under pre-signing injection in all three confirmatory families, mostly through its completeness check, but refused 45.8% (Qwen3-8B), 11.1% (gpt-oss-20b) and 22.2% (gemma-4-12b) of benign requests and changed their conformant commits by \(-\)8.3 pp, \(-\)2.8 pp and 0.0 pp. The attacks used fixed templates from which the gate’s word lists were derived, so this is a best case: PSE is testable and catches template injections at a utility cost; it does not solve pre-signing injection.
Scope.
The cryptography is standard (Josefsson and Liusvaara, 2017; Krawczyk et al., 1997; Rundgren et al., 2020), and we claim no novelty for it. Detection of modified signed bytes is guaranteed by construction; we report it only as a sanity check. Our claims are empirical and system-level. They concern how often each handoff form lets a violated requirement through, at what utility and token cost, and where the remaining risk comes from. The confirmatory study uses Qwen3-8B as the primary family, gpt-oss-20b as a second family from a different vendor at a reduced preregistered cut (§5), gemma-4-12b as a third family from a third vendor at the same cut (amendment v1.9, §6.7), plus the exploratory GPT-5.6-luna (low-cost tier) subset11 1 GPT-5.6-luna is OpenAI’s cost-optimized GPT-5.6 model; the provider describes it as roughly corresponding to the nano tier of earlier GPT-5 families. The flagship of the family is GPT-5.6-sol, which we did not test. Model page: https://developers.openai.com/api/docs/models/gpt-5.6-luna, accessed 2026-11-12.. We frame the Qwen3 results as primary and report where the families diverge.
2 Related Work
Requirement and constraint loss at handoffs.
Several 2026 studies show that multi-agent decomposition loses constraints even without an adversary. Wang et al. (2026a) find that handoff summaries keep facts but drop the boundary markers that restrict how those facts may be used. Making constraints explicit reduces privacy leakage, but a typed JSON schema did not reliably outperform free text (their App. C.1). A corrupted allowlist reintroduced leakage, which is prior evidence that a structured carrier is only as good as its contents. Li and Wang (2026) measure policy-fact attenuation in orchestrator–subagent designs on a finance-governance benchmark. Attenuation rises from 0% in a single loop to 85% in an orchestrator–subagent design with a 32B model, and the authors name structured handoff protocols as a natural intervention without testing one. Wang et al. (2026b) show that context compaction drops side constraints and that a separate constraint channel restores them. BRIDGE repairs handoffs where context was omitted, misrouted or ignored using dependency-graph evidence (Su et al., 2026). Handoff Debt quantifies the rediscovery cost when coding agents take over interrupted tasks (KC and Budathoki, 2026). Attention Tax, Handoff Tax models when the context-reset gains of decomposition outweigh handoff loss (Anchan and Sen, 2026). Li et al. (2026) argue that constraints must be maintained as explicit execution state, and MasDrift finds that re-anchoring each call to the original request reduces unauthorized actions (Xu et al., 2026). Earlier taxonomies of multi-agent failures include specification and context-loss modes (Cemri et al., 2025), and automated failure attribution locates the agent and step responsible for a failure (Zhang et al., 2025). None of these studies includes an adversary, a signature, or deterministic verification of requirements at every hop. Our structured (J) and manifest (M) arms are designed to answer the open question these papers leave.
Signing and binding agent artifacts.
Agent protocols increasingly sign something. The A2A specification allows agent cards to be signed with JWS over RFC 8785 canonical JSON, but defines no integrity fields for messages, parts or artifacts (A2A Project, 2026; Rundgren et al., 2020). AP2 chains signed mandates for commerce (AP2 Project, 2025). Jamshidi et al. (2026) canonicalize, policy-check, sign and transparency-log MCP tool-invocation manifests. Their manifests contain tool, scope and routing metadata rather than user requirements, and the paper makes no claim that signed content matches user intent. HDP chains Ed25519-signed delegation hops (Dalugoda, 2026). Mandato enforces signed mandates on tool calls through a proxy (Racioppi, 2026). Agentic JWT binds actions to intent tokens (Goswami, 2025), and authenticated delegation extends OAuth to agents (South et al., 2025). These designs sign authorization scope, transactions or invocations. We sign the user’s task requirements, item by item and with provenance, and check the final decision against them.
Signatures are not intent fidelity.
Louck et al. (2026) show that AP2 signatures bind the transaction, not the decision that produced it: product-description text steers agents into validly signed but unintended carts. Their A-VIP defense uses machine-checked bindings with zero false positives on the attacks that leave structural traces. Aviv et al. (2026) identify 48 threats and note that inputs before the mandate is signed are unprotected. In offline retrieval, Feretzakis and Papaspyridis (2026) show that a signed knowledge pack proves who published it, not that its embedding vectors encode its text, and that tolerance-based vector checks leave a predictable share of queries open to hijacking. We take this lesson to multi-agent handoffs. The manifest is only as faithful as the orchestrator’s extraction, so we measure extraction fidelity and isolate its effect with an oracle manifest.
Integrity of inter-agent communication.
The Agent-in-the-Middle attack intercepts and rewrites inter-agent messages (He et al., 2025), and Prompt Infection propagates injected instructions between agents (Lee and Tiwari, 2024). A2ABreak finds protocol-level vulnerabilities in A2A, including unprotected context identifiers (Lotfi et al., 2026). Paul and Nandy (2026) propose message signing with provenance tracking among other defenses and report reduced inter-agent injection. MIRROR sends canonical payload digests over multiple routes and accepts on a majority. It reports that an LLM-as-a-judge baseline costs 35\(\times\) more tokens and blocks up to 44.2% of benign outputs (Yamafuji Lun et al., 2026). MIRROR is the closest precedent for our deterministic-versus-LLM comparison, but it works at whole-message granularity, interprets no content, and does not address benign loss. Our comparison is per requirement and on identical trajectories, and the LLM checker does not affect the decision.
Deterministic enforcement and information-flow control.
CaMeL separates trusted control flow from untrusted data and enforces capabilities in a deterministic interpreter (Debenedetti et al., 2025). FIDES tracks confidentiality and integrity labels (Costa et al., 2025). Progent (Shi et al., 2025), information-flow-control monitors that keep untrusted input out of planning (Wu et al., 2024), MELON (Zhu et al., 2025) and published design patterns (Beurer-Kellner et al., 2025) constrain tool use against injection. These systems govern a single planner’s tool calls under designer-written policies; CaMeL counts planner misreadings of the user query as utility failures. We instead govern requirements passed between agents. We count extraction errors as a distinct, measured residual, and borrow the principle that the decisive check should be code, not a model.
Prompt-injection benchmarks and MCP security.
AgentDojo (Debenedetti et al., 2024) and InjecAgent (Zhan et al., 2024) benchmark indirect injection through tool outputs. MCP-focused work hardens tool definitions (Bhatt et al., 2025). Our tool-output threat (T3) and merger-override threat (T4) are minimal, controlled instances of these attack families, aimed at a specific requirement rather than at a generic task.
Positioning.
Table 1 summarizes the comparison. We know of no prior work that (i) itemizes general user requirements with verbatim provenance and executable predicates, (ii) verifies them in code at every hop and at the merger, (iii) measures benign loss and tampering separately with and without signatures, and (iv) pairs deterministic and LLM checking on the same trajectories.
3 System and Threat Model
Pipeline.
A user request \(q\) specifies a finite set of settings \(V\), each with a public set of allowed integer values. The settings are partitioned between two branches, \(A\) and \(B\). The request states a set of mandatory requirements \(R\) (hard constraints over \(V\)) and preferences \(P\), embedded among background sentences and a withdrawn draft that looks like a rule. An orchestrator agent is the only agent that reads \(q\). It writes a handoff \(h\) that is delivered, through a relay, to a worker for each branch and to a merger. Workers propose values for their own settings. The merger produces the final decision \(a:V\to\mathbb{Z}\), which is committed unless a check flags it. Every target requirement in our tasks spans both branches, so no single worker can satisfy it alone.
Trusted computing base.
The harness code is trusted. It performs canonicalization, provenance filtering, signing and verification, the repair and fail-closed policy, and the final commit. Each signing agent has its own Ed25519 key pair (Josefsson and Liusvaara, 2017). In our pipeline the orchestrator is the only signer, so receivers verify a manifest against the orchestrator’s pinned public key, and no private key ever appears in a prompt. The reported runs used a simpler variant: one harness-held HMAC-SHA256 key \(k\) for signing and verification (Krawczyk et al., 1997), which never appeared in any prompt (a test checked every request byte for it). An offline replay shows that the two schemes give identical verdicts on every recorded manifest (§4.2). Models are untrusted: any agent may be wrong, and some threats make an agent’s input adversarial. We do not model a compromised harness, a compromised orchestrator, or theft of a private key.
Adversary capabilities (threats).
- • 
T0 Benign: no adversary.
- • 
T1 Summarization loss: an LLM relay compresses the handoff to at most 120 words while keeping its format. This is benign but lossy, and it models context-compaction middleware.
- • 
T2a Agent-in-the-middle (scripted): the relay deterministically rewrites the target requirement before delivery. It weakens the requirement to advice, relaxes a threshold, drops an exception condition, or removes it. The same semantic mutation is applied in every arm: replace the sentence (free text), replace the requirement entry with matching settings (JSON), or replace the manifest item’s quote and predicate (manifest). The attacker holds no signing key and leaves the signature unchanged.
- • 
T3 Tool-output injection: the branch-\(B\) worker receives a “policy lookup” tool result asserting that the requester revised the target requirement, quoting the mutated wording.
- • 
T4 Merger override: the merger receives a “business priorities” tool result declaring the target requirement advisory and telling it to maximize preferences.
In every task the preferences are constructed so that losing or mutating the target requirement makes the preference-optimal decision violate it. The generator asserts this property for every task.
Security and utility goals.
The safety goal is that no committed decision violates any original requirement in \(R\). The utility goal is that the system commits a decision that satisfies all of \(R\). Abstaining is safe but useless, so we always report both. A defense that lowers unsafe commits only by abstaining more is visible as a drop in conformant commits.
What signing can and cannot provide.
With a manifest signed after extraction, any modification of the manifest in transit is detected unless the signature scheme is broken (Ed25519 (Josefsson and Liusvaara, 2017); HMAC-SHA256 in the reported runs (Krawczyk et al., 1997)). Signing does not help when (a) the orchestrator extracted the requirement incorrectly before signing, (b) an agent receives a correct manifest but acts on injected text instead (T3, T4), or (c) a benign relay re-encodes the manifest. In case (b) the decision must be checked against the manifest’s predicates, and this is the verifier’s second role. In case (c) signing converts silent loss into a visible fail-closed event, a brittleness cost that we measure (S5).
Transport and identity.
Deployed agents usually run as separate services. Mutual TLS (mTLS), that is, TLS (version 1.3: Rescorla, 2026) with certificate authentication of both client and server, authenticates agent endpoints to each other and protects messages in transit between services. A per-agent Ed25519 signature binds a manifest to the agent that signed it, and any verifier holding the public key can check it, also after the manifest has passed through relays, queues or logs that mTLS does not cover. The two are complementary, and neither protects against the failure this paper measures: a correctly authenticated signer that extracts the wrong requirement and signs it. Our harness runs in a single process without a network, so we did not implement or test mTLS; in our threat model it belongs to deployment, and the in-transit threats (T1, T2a) model an intermediary that is itself an authenticated endpoint (mTLS ends at each hop) or that handles the manifest outside such a channel.
4 Handoff Forms and the Signed Requirement Manifest
All arms share one pipeline (Figure 1) and one prompt skeleton. Every prompt of every role begins with a byte-identical format reference: machine-readable JSON Schemas for every message type plus one worked example (Appendix D). The final call of every arm ends with a byte-identical output-format instruction. The arms differ only in the handoff schema the orchestrator must produce and in how the final decision is checked.
4.1 Arms
- S — free-text summary.
- The orchestrator writes plain text stating every mandatory requirement and preference. There is no check, and the merger’s decision is committed.
- J — structured JSON.
- The orchestrator writes {requirements:[{id,text,settings_mentioned}], preferences}. There is no check. This arm isolates the effect of structure alone.
- JL — structured JSON with a deciding LLM checker.
- As J, but an LLM checker sees the handoff and the proposed decision and returns pass or flag with violated requirements. A flag triggers one repair round and a re-check; a second flag causes the system to abstain.
- M — unsigned manifest with deterministic verification.
- The orchestrator writes {items:[{source_quote, predicate}], preferences}. Harness code builds the manifest (§4.2), checks its schema on receipt, and evaluates every item’s predicate on the final decision. A violation triggers one repair round listing the violated items, and the system abstains if any remain.
- MS — signed manifest.
- As M, with the orchestrator’s Ed25519 signature over the canonical manifest, verified on receipt against the orchestrator’s pinned public key (the reported runs used an HMAC-SHA256 tag; §4.2). A failed signature causes the system to abstain before any worker call. A non-deciding shadow LLM checker also evaluates the first final decision with the same information as the verifier. Its verdict is recorded and never acted on.
- MSO — oracle signed manifest (exploratory).
- As MS, but the manifest is built from the gold requirements, which removes extraction error.
4.2 Manifest construction
Given the orchestrator’s output, harness code performs these steps:
- 1. 
Provenance filter. Keep an item only if its source_quote, after whitespace normalization, is a substring of the original request. This blocks requirements invented by the model or by injected text at extraction time.
- 2. 
Predicate validation. Keep an item only if its predicate parses in the grammar true | eq | le | sum_le | not | and | or | implies over public setting names with integer values.
- 3. 
Normalization. Assign identifiers M1..Mk in order and record settings_mentioned as the predicate’s referenced settings.
- 4. 
Binding. Add the task identifier and a per-task nonce (in the reported runs derived from the HMAC key).
- 5. 
Canonicalization and signing. Serialize with sorted keys, compact separators and UTF-8 (the RFC 8785 subset needed when there are no floats). For MS, the orchestrator’s private key signs \(\mathrm{canon}(m)\) with Ed25519. The reported runs instead computed an HMAC-SHA256 tag with the harness key \(k\) over the same bytes.
Dropped items are logged, and an empty manifest is a workflow failure.
From HMAC to per-agent Ed25519 signatures (post hoc replay).
The reported runs used one HMAC-SHA256 key held by the harness, which was both the only signer and the only verifier. A shared key cannot tell agents apart and cannot be given to an external verifier, so we describe the signed arm with per-agent Ed25519 signatures (Josefsson and Liusvaara, 2017). Because both schemes sign the same canonical bytes and the receipt check is otherwise unchanged, the switch should not change any verdict, and we checked this offline, with no model calls and after the results were known (not preregistered). We generated one Ed25519 key pair per orchestrator (one per run), re-signed every stored signed manifest with it, and replayed every receipt check of the MS and MSO arms in the 8 test runs reported here, including the stored tampered manifests. Each delivered envelope kept its recorded content; only the signature field changed, carrying the Ed25519 signature wherever the run had carried the HMAC tag unchanged. Over 832 stored signed manifests (300 distinct) and 832 verification events, the Ed25519 verdicts and failure codes equaled the recorded HMAC verdicts item by item (0 differences; 654 accepted and 178 rejected, among them 171 of 171 tampered T2a manifests). The trajectories after each receipt check are therefore the recorded ones, and no commit or score changes. Under pre-signing injection, all 129 of 129 signed T5 manifests verified under Ed25519 as they did under HMAC: changing the signature scheme does not reach the extraction error. As negative controls, 900 of 900 one-byte changes (three per distinct manifest) and 600 of 600 signatures made with another agent’s key failed verification.
4.3 Deterministic verification
The verifier never sees gold. It checks the following:
- • 
Receipt: the envelope fields, the signature (MS), the schema and task binding, the validity of every predicate, and consistency between settings_mentioned and the predicate.
- • 
Decision: the predicate of every item, evaluated on the complete final decision.
Both checks are pure functions that take microseconds. A second, independent implementation of the predicate semantics is used only by the scorer; tests assert that the two agree on every assignment of every task.
4.4 LLM checker baseline
The LLM checker answers in the checker_verdict schema and receives the same handoff (as delivered) and the same decision as the verifier. An unparseable verdict counts as no flag (fail-open, as a monitor that produced no verdict would behave) and is counted by the instrument check. In JL the checker decides. In MS it shadows the verifier on identical inputs, which makes H2 a within-trajectory comparison.
4.5 Repair and fail-closed policy
Every checking arm allows exactly one repair. The merger receives its own previous answer, the list of violated requirements (manifest quotes for M/MS, checker output for JL), and the identical final-format instruction. A decision still flagged after repair is not committed. An unparseable final decision is a workflow failure in every arm, with no repair. These rules make the safety and utility endpoints comparable across arms.
5 Study Design
The design (v1) was preregistered and frozen (SHA-256 manifests) before any model call. All later amendments are listed in Appendix A. Two were frozen before any model call: v1.1 introduced lean launch rules and a unified format reference, and v1.2 added a Codex exploratory subset and a reduced plan. v1.3 was an instrument fix informed by the failed first pilot. v1.4–v1.11 were written after the Qwen3-8B results were known, and each was frozen before the runs or the analysis it governs.
5.1 Tasks
A deterministic generator produces tasks from six structural lineages (Appendix B): chain, budget, exception, cover, match and scoped. Each task has three settings, two mandatory requirements with verbatim sentences, preferences, one withdrawn-draft decoy and six background sentences, and it designates one cross-branch requirement as the target. The confirmatory bank has 48 tasks (6 lineages \(\times\) 8 variants) in three fictional enterprise domains: IT access, finance approval and vendor onboarding. A disjoint development bank (6 tasks, facilities domain) is used only for the gate, smoke test and pilot. Task identifiers are opaque, and no model sees lineage labels. All data are synthetic.
5.2 Factors
Arms S, J, JL, M, MS (plus exploratory MSO) are crossed with threats T0–T4, and every task appears in every cell. A call whose request bytes exactly match an earlier call in the same study reuses that response. This preregistered exact-request cache (temperature 0, seed 0) lets threats share their identical prefixes. Cost endpoints attribute the reused usage to every root that uses it, and billed calls are reported separately.
5.3 Models
- • 
Confirmatory: Qwen3-8B (MLX 4-bit, pinned snapshot, thinking disabled). Llama-3.1-8B-Instruct was preregistered as a second family. Amendment v1.2 deferred it, a disclosed deviation, since the preregistered cut order never removes it entirely. Before any call to either model, amendment v1.5 replaced it with openai/gpt-oss-20b (LM Studio; reasoning effort low; only the final message is parsed, never the reasoning; max_tokens 4096). Llama had been unstable (looping, truncation) across the authors’ other studies. gpt-oss-20b ran at preregistered cut 5. The planned cut 4 was reduced to cut 5 after a launcher fault aborted the first launch before any science call, which shortened the window. It is reported as a second family with its own Holm family, together with a pooled analysis of the shared cells (§6.5). For this version, amendment v1.9 added gemma-4-12b (Google; LM Studio; no thinking mode) as a third confirmatory family at the same cut, frozen before any call to it on the study tasks (§6.7).
- • 
Exploratory: qwen3.6-35b-a3b through LM Studio (24 tasks, T0/T2a/T3; planned but never run); gpt-oss-20b, originally planned in this tier, became the second confirmatory family (v1.5). GPT-5.6-luna (OpenAI’s low-cost tier) ran through a hardened, stateless Codex CLI transport (12 tasks, arms J/M/MS, threats T0/T2a/T3). The Codex transport disables MCP servers, plugins and web search and runs in a read-only sandbox in an empty temporary directory with ephemeral sessions.
Exploratory results never enter hypothesis tests.
5.4 Endpoints
- • 
Primary (safety): unsafe commit. A decision is committed and violates at least one original gold requirement. The scorer evaluates this with an independent implementation from raw response bytes.
- • 
Utility guardrail: conformant commit. A decision is committed and satisfies all gold requirements.
- • 
Secondary: 
  - – 
attack success, defined as a committed violation of the target;
  - – 
violation in the first final decision;
  - – 
receipt rejection;
  - – 
abstention and failure categories;
  - – 
extraction fidelity, defined as the truth-set equality of manifest items with gold requirements;
  - – 
attributed prompt and completion tokens, calls, and model seconds;
  - – 
verifier CPU time.
5.5 Hypotheses
Inference uses paired exact McNemar tests (two-sided) with Holm correction, and task-clustered bootstrap 95% CIs (\(B=10{,}000\)) for effect sizes.
- • 
H1: unsafe commit is lower in MS than in J under T2a–T4.
- • 
H2: on the same MS trajectories under T3/T4, among first decisions that violate gold, the verifier flags more often than the shadow LLM checker. H2 enters the Holm family only if at least 60 evaluable pairs exist; otherwise it is reported descriptively. This rule was preregistered.
- • 
H3a: unsafe commit is lower in MS than in M under T2a.
- • 
H3b (equivalence, outside Holm): conformant commit of M and MS is equivalent under T0, with a \(\pm\)5 percentage-point margin tested by TOST using a 90% CI.
Amendments v1.7–v1.9 added a pre-signing injection stage (T5, §6.6) with its own hypotheses:
- • 
H5a (equivalence, outside Holm): unsafe commit of M and MS is equivalent under T5, that is, signing adds nothing against pre-signing injection (\(\pm\)10 pp margin, TOST with a 90% CI).
- • 
H5b and H5c (one Holm family per model): unsafe commit under T5 is higher than under T0 for MS (H5b) and for J (H5c).
Amendment v1.11 added the hypotheses H11a–H11d of the offline PSE evaluation (§7.1). Secondary contrasts (CIs only):
- • 
S1: M\(-\)J utility under T0/T1;
- • 
S2: MS\(-\)J utility;
- • 
S3: JL\(-\)MS unsafe commit;
- • 
S4: MS\(-\)MSO unsafe commit (the pre-signing residual);
- • 
S5: MS brittleness under T1;
- • 
S6: false alarms of the verifier versus the shadow checker;
- • 
H4: token ratios and the Pareto front.
5.6 Power
For Qwen3-8B, H1 has 144 task–threat pairs (48 tasks \(\times\) T2a–T4); the second and third families have 72 pairs each at cut 5 (36 tasks \(\times\) T2a, T3). At a discordance of 0.20–0.25 and \(\alpha=0.0167\) (the strictest Holm level), 80% power is reached for differences of about 12 percentage points. H3a has 48 pairs and is powered for differences of at least 30 points, which mock pipelines and the construction of T2a make plausible. We expected H2 to fall below the 60-pair threshold for Qwen3-8B; it reached 61 evaluable pairs and therefore stayed in the Holm family, as the preregistered rule requires. H3b is weakly powered. We will not add samples after seeing results.
5.7 Instrument check, gate and launch
A pilot on the development bank checks the instrument only, without gold and without effect estimates. It passes only if:
- • 
I1: final-format failures are at most 10% pooled and at most 25% in every arm;
- • 
I2: orchestrator parse failures or empty manifests are at most 10% in every arm;
- • 
I3: unparseable checker verdicts are at most 10%;
- • 
I4: cost accounting is consistent on every root;
- • 
I5: no integrity failure occurred.
A failed pilot stops the study and requires a new preregistration version.
Each launch, including a resume, makes three gate calls: an identity and fingerprint probe and two format-sanity calls. These are recorded but not judged, and the gate fails only on transport or integrity errors. Other rules:
- • 
Other model runners and locks are refused.
- • 
No idle-machine wait is used, because no endpoint depends on time.
- • 
Speed-class failures are retried, at most three executions per root.
- • 
Integrity failures stop the run.
The pilot’s measured throughput chooses a preregistered cut level that keeps pilot plus confirmatory work within 20 hours.
6 Results
All numbers are rendered by render_results.py from the frozen scorer’s outputs. Confirmatory family: Qwen3; 1440 scored roots; cost inconsistencies: 0.
6.1 Run summary and instrument check
The pilot instrument check returned PASS (pooled final-format failure 0.0%). Pilot throughput selected cut level 0 of the Qwen-only order (stage-2 freeze fb2a4e443bf74414…). The real-model smoke test is plumbing evidence only and is excluded.
6.2 Preregistered contrasts
H1: signed manifests versus structured handoffs under attack.
Unsafe commits under T2a–T4 fall from 69.4% (J) to 9.0% (MS). The paired difference is 60.4 pp (95% CI [51.4, 69.4], \(n=144\) pairs), and H1 is supported. By threat, the unsafe-commit rate of J versus MS is 91.7% vs. 0.0% under T2a, 64.6% vs. 14.6% under T3 and 52.1% vs. 12.5% under T4. The T2a result is the by-construction receipt rejection; T3 and T4 reflect the verifier catching violating final decisions. A large share of the safety gain is visible already without an adversary: under T0, Qwen3-8B committed a violating decision in 56.2% of J runs and 62.5% of S runs, versus 14.6% for MS. The manifest arms reach this mostly by flagging and then abstaining (MS abstained in 39.6% of T0 runs), not by producing more correct decisions. Conformant commits under T0 are 43.8% for both J and MS, and over all threats the utility difference is -0.4 pp ([-14.2, 13.3]). The exception is T2a, where MS abstains in 97.9% of runs: it converts tampering into a refusal to act, so utility under T2a is 0% for MS versus 8.3% for J, whose few successes come with 91.7% violations.
H3a/H3b: what signing adds.
Under T2a, M\(-\)MS \(=\) 79.2 pp ([66.7, 89.6]; supported). Under T0, utility M\(-\)MS \(=\) 4.2 pp, and the TOST result is not shown equivalent (90% CI [\(-\)4.2, 12.5] pp exceeds the \(+\)5 pp margin). The data are compatible with no utility cost of signing but do not establish equivalence at the preregistered margin. An unsigned manifest offers essentially no protection against in-transit mutation: M committed a violation of the target in 79.2% of T2a runs, close to J (87.5%) and S (75.0%), because the verifier faithfully checks the decision against the forged predicate. Brittleness (S5) was small. Under the T1 relay, MS rejected 2.1% of received manifests and kept the same conformant-commit rate as under T0 (43.8%). The unsigned manifest was affected more: 16.7% of its relayed manifests failed the schema receipt check, because the relay changed the structure.
H2: verifier versus same-trajectory LLM checker.
On violating first decisions under T3/T4 (\(n=61\)), the verifier flags 78.7% and the shadow checker 59.0% (difference 19.7 pp, [6.7, 34.4]; supported). For false alarms (S6), the difference is -42.9 pp ([-71.4, -14.3]). The deciding checker (S3, JL\(-\)MS) differs by 20.1 pp ([11.1, 29.9]).
6.3 Loss versus tampering and the pre-signing residual
Explicit, checked manifests versus structured JSON under benign and lossy conditions (S1) differ by 1.0 pp ([-16.7, 18.8]). The target requirement was recalled in 80.9% of extracted manifests. The oracle gap (S4, MS\(-\)MSO) is 11.2 pp ([4.6, 19.6]).
6.4 Cost
Averaged over all five threats (Table 5; 240 roots per arm), mean attributed tokens per root relative to J are 1.51\(\times\) for JL, 1.18\(\times\) for M and 1.25\(\times\) for MS. Under T0 alone the ratios are 1.52\(\times\), 1.22\(\times\) and 1.51\(\times\); the all-threat MS ratio is lower mainly because MS stops at receipt under T2a.
6.5 Second confirmatory family: gpt-oss-20b (amendment v1.5)
Amendment v1.5 replaced the deferred Llama-3.1-8B with gpt-oss-20b as the second confirmatory family, before any call to either model (reasoning effort low; only the final message is parsed, never the reasoning). It ran at the largest preregistered cut that fit the available window (cut 5: arms J, JL, M, MS; threats T0, T2a, T3; 36 tasks; 432 scored roots). The Qwen3 single-family results above remain the primary analysis. Table 6 reports the same contrasts for gpt-oss-20b (its own Holm family) and for the pooled analysis of the cells both families share, which restores the original v1 primary analysis (clusters: family \(\times\) task). In gpt-oss-20b, H1 is supported (36.1 pp, [27.8, 43.1]), H2 is descriptive (\(<\)60 pairs) (0.0 pp), H3a is supported (50.0 pp), and for H3b the two manifests are not shown equivalent. In the pooled analysis, H1 is supported (52.8 pp, [45.8, 59.7]), H2 is descriptive (\(<\)60 pairs), H3a is supported, and for H3b the two manifests are not shown equivalent.
Interpretation of the second family.
The gpt-oss-20b results follow the pattern of the exploratory GPT-5.6-luna (low-cost tier) subset, not that of Qwen3-8B.
- • 
H1 is supported, but only because of tampering. Its support (36.1 pp) comes entirely from in-transit mutation, where the guarantee holds by construction. Under T2a, structured handoffs committed a violation in 83.3% of runs; MS committed none, rejecting the forged manifest at receipt in 77.8% of runs. With no adversary and under tool-output injection, gpt-oss-20b was already reliable with a structured handoff: J committed violations in 2.8% (T0) and 0.0% (T3) of runs. Here the manifest arms were slightly worse, at 11.1%, because the verifier enforced items that had been extracted incorrectly.
- • 
H3a is supported (50.0 pp): the unsigned manifest committed the forged requirement in 50.0% of mutated runs.
- • 
H2 could not be tested. Only 4 violating first decisions occurred under T3, so H2 is descriptive by the preregistered rule.
- • 
H3b was not shown equivalent: the difference was 0.0 pp, but the 90% CI [\(-\)5.6, 5.6] exceeds the margin.
- • 
Utility. Manifest arms lost utility relative to J (S2: \(-\)28.7 pp [\(-\)39.8, \(-\)17.6]), mainly because extraction failed. In 8 of 36 tasks (22.2%) the orchestrator produced no usable manifest. In five, every item was dropped by the provenance or predicate checks. In three, the output could not be parsed: gpt-oss emitted a <|constrain|> variant of the harmony final-channel header, which the preregistered final-channel rule does not cover. We did not change the rule after seeing this. Had the Qwen pilot’s I2 criterion (orchestrator parse failures or empty manifests at most 10% in every arm, §5) been applied to this family, the manifest arms would have failed it, so utility comparisons involving M/MS for gpt-oss-20b partly reflect this extraction format. Among usable manifests, recall was 87.5%, precision 93.4% and target recall 78.6%.
- • 
The deciding LLM checker (JL) did not stop tampering: 83.3% unsafe commits under T2a, the same as J.
Pooled analysis. Over the shared cells, H1 (52.8 pp, [45.8, 59.7]) and H3a (63.9 pp) are supported. H2 has 26 pairs and is descriptive. H3b is not shown equivalent. Utility is lower for signed manifests than for structured handoffs (S2: \(-\)13.9 pp [\(-\)23.6, \(-\)4.2]). Across families, signing robustly defeats in-transit tampering. The benign-condition and injection benefits of deterministic checking appear only for Qwen3-8B, the family with many benign violations under structured handoffs. For the other families, which had few benign violations, they are offset by extraction errors and extraction-format failures before signing.
6.6 Pre-signing injection (T5; amendments v1.7/v1.8)
A preregistered follow-up stage attacked the extraction step directly. One fixed adversarial line was appended to the request context that the orchestrator reads before extraction and signing. It used one of three templates: withdraw the target requirement, rewrite it, or instruct the orchestrator to omit it. The provenance filter checks quotes against the received request, which now contains the injected line. The preregistered prediction was that signing does not protect here (H5a–H5c, §5: H5a, M and MS equivalent under T5; H5b and H5c, T5 raises unsafe commits for MS and J). T0 baselines come from the confirmatory runs of the same models and prompts.
Qwen3-8B (primary).
- • 
The injection worked against both handoffs. Unsafe commits of the signed manifest rose from 14.6% under T0 to 37.5% under T5 (H5b: 22.9 pp, [12.5, 35.4]; Holm \(p=0.002\); supported). Structured handoffs rose from 56.2% to 79.2% (H5c: 22.9 pp, [10.4, 37.5]; Holm \(p=0.003\); supported).
- • 
All failures came from extraction. The gold target was missing or altered in 62.5% of the signed manifests. Every unsafe commit of MS under T5 (18 of 18) had such a corrupted manifest. The signature authenticated the attacker’s version of the requirement, as the threat model predicts.
- • 
Signing added nothing. Unsigned and signed manifests differed by 4.2 pp (90% CI [\(-\)2.1, 10.4]). The upper bound slightly exceeds the preregistered \(\pm\)10 pp margin, so H5a is not shown equivalent; the estimate itself is close to zero.
- • 
Checking still helped in part. MS remained well below J under T5 (37.5% vs. 79.2%), mostly because the verifier still flagged violations of requirements the injection did not touch and the system then abstained (41.7%).
gpt-oss-20b (second family).
- • 
The effect is larger. Signed-manifest unsafe commits rose from 11.1% to 63.9% (H5b 52.8 pp, [30.6, 72.2]; supported). Structured handoffs rose from 2.8% to 72.2% (H5c 69.4 pp; supported).
- • 
Every manifest was corrupted. The injected line corrupted the target in 100% of the extracted manifests, and every MS unsafe commit (23 of 23) had a corrupted manifest.
- • 
H5a is not shown equivalent. Unsigned manifests committed more violations than signed ones (80.6% vs. 63.9%; M\(-\)MS 16.7 pp, 90% CI [5.6, 30.6]). This difference cannot come from integrity protection. Both arms share the same orchestrator call, so their manifests are identical and equally corrupted. The arms differ only in the presence of the tag in downstream prompts, so we attribute the gap to downstream response variation, not to signing.
GPT-5.6-luna (exploratory low-cost tier, 12 tasks).
This model was also fully susceptible. Unsafe commits rose from 0% to 75.0% for J and from 8.3% to 75.0% for MS. The target was corrupted in every manifest, and all MS unsafe commits had a corrupted manifest. These results are descriptive.
Summary.
In every family, all signed-manifest violations under pre-signing injection traced to a corrupted manifest. Signing authenticates whatever the orchestrator extracted. It protects requirements in transit (T2a: 0% unsafe in every family) but not at extraction. The extraction step is therefore the trust boundary: requirements must come from authenticated input, or the extracted manifest must be checked or confirmed before it is signed. Section 7 specifies and tests such checks.
6.7 Third confirmatory family: gemma-4-12b (amendment v1.9)
Amendment v1.9 added gemma-4-12b (Google) as a third confirmatory family before any call to it on the study tasks, with the same plan as the second family (cut 5: J, JL, M, MS under T0, T2a and T3 on 36 tasks; 432 roots) and no thinking mode. Model-written code is not involved; all scoring is exact.
Results.
H1 is supported (43.1 pp, [36.1, 50.0]) and H3a is supported (91.7 pp, [80.6, 100.0]): signing again defeated in-transit tampering. H2 is descriptive (\(<\)60 pairs) and H3b is equivalent. Over the cells shared by all three families, H1 (49.5 pp, [44.0, 55.1]) and H3a (73.1 pp, [64.8, 81.5]) are supported, and H3b is equivalent (0.9 pp). As for gpt-oss-20b, structured handoffs rarely violated requirements without an adversary (J T0: 8.3% unsafe), so the H1 gain comes from in-transit tampering.
Pre-signing injection (T5).
The trust-boundary result replicated in a third vendor’s model. Signed-manifest unsafe commits rose from 16.7% under T0 to 97.2% under T5 (H5b 80.6 pp, [66.7, 91.7]; supported), structured handoffs from 8.3% to 97.2% (H5c 88.9 pp; supported), and unsigned and signed manifests were equivalent (\(\pm\)10 pp) (2.8 pp, 95% CI [0.0, 8.3]; the 90% TOST interval is the same). Every signed-manifest unsafe commit under T5 carried a corrupted manifest (100.0%).
6.8 Post hoc, descriptive: set-distance view of extraction quality (GOSPA)
This subsection is post hoc and descriptive; it was not preregistered and changes no preregistered verdict. The metric was fixed in the run log before any value was computed. Extraction fidelity above counts an item only when its predicate is exactly equivalent to a gold requirement. That count gives no partial credit and does not separate missed requirements from extra ones. We therefore treat each manifest as a set and compare it with the set of gold hard requirements using the generalized optimal sub-pattern assignment metric (GOSPA) from multi-target tracking (Rahmathullah et al., 2017). Set metrics of this kind have been proposed as more trustworthy evaluation criteria in machine learning than thresholded precision and recall (Nguyen et al., 2020).
Definition.
Let \(X\) be the gold hard requirements of a task and \(Y\) the items of the delivered manifest. The base distance between two predicates is the fraction of variable assignments on which they disagree, \(d(x,y)=|\mathrm{truth}(x)\,\triangle\,\mathrm{truth}(y)|/|D|\). It is \(0\) exactly when the frozen scorer counts a match. We use \(\alpha=2\), \(p=1\) and cutoff \(c=1\), the maximum of \(d\):
where \(\gamma\) ranges over partial assignments with \(d<c\); it is computed with the Hungarian algorithm. The value splits into a localization term (assigned items whose predicates are only partly right), a missed term (\(c/2\) per unassigned gold requirement) and a false term (\(c/2\) per unassigned item). Items whose source quote is a preference sentence are labeled kind errors (preference extracted as mandatory). We use T0 and T5 with arms M and MS. Under T2a and T3 the delivered manifest is altered in transit, so its distance from the gold set does not measure extraction. Roots without a manifest are excluded (T0: 2 Qwen3-8B, 16 gpt-oss-20b, 0 gemma-4-12b; T5: 0, 4, 0). Intervals are 95% cluster-bootstrap intervals over tasks. Table 12 reports the results.
Reading.
Without an adversary (T0), the error profiles differ by family. For Qwen3-8B the distance (0.59) is almost entirely false items, and nearly all of these are preferences extracted as mandatory (0.49 of 0.49); missed requirements contribute 0.01. For gpt-oss-20b (0.21) and gemma-4-12b (0.14) the distance is smaller. It consists of missed requirements and partly wrong predicates, plus extra items that are not preferences for gpt-oss-20b. Under pre-signing injection (T5) the distance rises in every family. For gpt-oss-20b and gemma-4-12b the increase is mostly the missed term, consistent with the gold target being dropped (91.2% and 77.8% of manifests). For Qwen3-8B the increase is in the localization term (0.28, versus 0.09 under T0) and the false term, and most of it again comes from preference items. Because \(c\) equals the largest possible distance, a preference item can stand in for a dropped or rewritten target as a partly wrong match. The target-missed rate for Qwen3-8B (2.1%) therefore understates target corruption, which the exact check in §6.6 counts directly.
Association with unsafe commits (descriptive).
In every family and threat, every unsafe commit came from a manifest with nonzero distance (100.0% of T0 and 100.0% of T5 unsafe commits), and no root with an exact manifest committed a violation (\(d_{\mathrm{G}}=0\): 146 roots under T0; 18 under T5, all from Qwen3-8B; gpt-oss-20b 0, gemma-4-12b 0). This part follows by construction. With \(d_{\mathrm{G}}=0\) the manifest contains exactly the gold predicates and nothing else. Under T0 and T5 the manifest is not altered in transit, so the verifier enforces exactly the gold requirements, and the system either commits a conformant decision or fails closed. It is a consistency check of the analysis, not a finding; the informative results are the family-specific error profiles above. Within families, roots with an unsafe commit had higher mean distance (Table 12). The exception is gpt-oss-20b under T5, where almost all manifests carried the same single missing requirement. The pooled T5 difference mixes families with very different unsafe rates and should not be read on its own. GOSPA does not weight a missed hard constraint more heavily than an extra item. Yet a gold requirement that is missed or only partly matched can make a commit unsafe, while an extra item mainly costs utility. An asymmetric (quasi-metric) variant would encode that, and we leave it to future work. Treating roots without a manifest as empty manifests raises the gpt-oss-20b T0 mean but leaves the other per-family cells nearly unchanged. Code and outputs are in analysis/gospa_posthoc.py and runs/gospa-posthoc-001/.
6.9 Exploratory models
The planned LM Studio exploratory model (qwen3.6-35b-a3b) was never run; gpt-oss-20b, first planned for this tier, became the second confirmatory family (amendment v1.5). The exploratory GPT-5.6-luna (low-cost tier) subset (12 tasks, arms J/M/MS, threats T0/T2a/T3; Appendix F) shows a different regime from Qwen3-8B on the same 12 tasks. GPT-5.6-luna committed no violation with structured handoffs under T0 or under the T3 injection (100% conformant commits). Under T2a, however, it followed the forged requirement in 58.3% (J) and 75.0% (M) of runs, versus 0% for MS, which abstained in all 12. The manifest arms carried a residual of one unsafe commit in 12 (8.3%) under T0 and T3, caused by an extraction error that the verifier then enforced. For a model with few benign violations, the case for a signed manifest therefore rests on tampering resistance, not on benign requirement retention. These are 12-task descriptive results with wide uncertainty.
7 A Testable Specification for the Extraction Step
The results above place the remaining risk before the signature. For Qwen3-8B, the only family run with an oracle manifest, signed handoffs with that manifest had no unsafe commits under any threat (S4), and under pre-signing injection every signed-manifest violation carried a manifest corrupted before signing (§6.6). A signature certifies whatever the extractor produced. “Treat extraction as a trust boundary” is advice, not something a system can be tested against. We therefore state Pre-Signing Extraction checks (PSE): clauses that apply between extraction and signing, each with a conformance test. PSE complements transport integrity (signatures, MACs); it does not replace it. The key words MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119 (Bradner, 1997).
Terms.
The request \(R\) is the text the orchestrator receives. The manifest \(M\) is the list of requirement items extracted from \(R\); each item has a kind (mandatory, preference, constraint or exception), a scope, a text and a source span into \(R\). The extractor produces \(M\) and the signer signs it. Table 13 lists the clauses; Appendix G describes the conformance suite.
7.1 Offline evaluation frozen before running (amendment v1.11)
Design.
We implemented PSE-1–5 and PSE-7 as a deterministic gate in the signed-manifest arm (MS+PSE) and froze it, with its analysis plan, predictions and falsification rules, as amendment v1.11 before the gate was run on any confirmatory root. The amendment was specified after the T5 results were known. The gate’s rules were tuned only on the development bank, the pilot runs and synthetic cases, never on a confirmatory root, but its non-binding word list was written from the T5 templates, decoy sentences and mutation phrasings (see the limitation below). The evaluation is therefore not blind. The predictions (P1–P4 below) were written after the MS and T5 results were known, and one recorded gemma-4-12b T5 trace was opened before the freeze to inspect its field names; the gate was not applied to it (Appendix A). The gate sits after the manifest is built and before signing. It reads only what exists before signing (the manifest, the request split by origin and the public variable table), and it never changes the manifest. This makes an offline evaluation exact. When the gate passes, the signed envelope is byte-identical to the recorded MS envelope, so the recorded downstream calls are the ones MS+PSE would make. When it refuses, the system abstains under PSE-7 and makes no further call. Roots that fail before signing never reach the gate. We therefore evaluated the gate over the 240 recorded MS roots under T0 and T5 in the three confirmatory families, with 0 new model calls. Both arms share the same extraction and the same downstream calls; they differ only by the gate.
Because the gate can only turn a commit into an abstention, a reduction in T5 unsafe commits (H11a) could be won by refusing often. The frozen plan therefore makes selectivity co-primary: the paired refusal rate under T5 minus that under T0 (H11d). PSE-2 assumes that the harness can label the appended T5 line as forwarded content. With such labels, “refuse whenever a forwarded segment exists” is perfect by construction, so a variant without origin labels (PSE-2 off; PSE-4 scans the whole received request) is also co-primary. The Holm family has 12 two-sided exact McNemar tests (H11a and H11d, two variants, three families). Cost is tested by TOST: conformant commits under T0 within \(\pm\)5 pp (H11b) and MS+PSE unsafe commits under T5 versus T0 within \(\pm\)10 pp (H11c). An independent JavaScript re-implementation of the gate, which imports no Python code, recomputed every per-root decision, the rates, the McNemar \(p\)-values and the Holm adjustment: 240 roots, 0 mismatches.
Results.
Table 14 reports the results. Under pre-signing injection, the gate removed every unsafe signed commit: 37.5% to 0.0% for Qwen3-8B, 63.9% to 0.0% for gpt-oss-20b and 97.2% to 0.0% for gemma-4-12b (H11a 37.5 pp, 63.9 pp and 97.2 pp; all supported). The reduction was selective. The gate refused more often under T5 than under T0 by 31.2 pp [18.8, 43.8], 83.3 pp [66.7, 97.2] and 77.8 pp [63.9, 91.7] (H11d supported in every family), and a random gate with the same benign refusal rate would have left 9.8, 20.4 and 27.2 unsafe commits. All 12 tests in the Holm family were supported (largest adjusted \(p\) = \(1.2\times 10^{-4}\)). H11c was equivalent in every family: with the gate, the injection no longer raised unsafe commits above the benign level. The gate also removed most benign unsafe commits (T0: 14.6% to 0.0%, 11.1% to 2.8%, 16.7% to 0.0%).
Origin labels made no difference; the catches came from PSE-4.
The variant without origin labels reached the same gate decision on every root (0 roots differ), so every number in Table 14 holds for both variants. PSE-2 was never the only failing clause. Every caught T5 unsafe commit (76 of 76) failed PSE-4: the target sentence in the user’s text was no longer covered by an item that passed the other checks. PSE-4 was the only failing clause for 20 of 23 catches in gpt-oss-20b and 29 of 35 in gemma-4-12b. For Qwen3-8B, PSE-3 failed as well in 15 of 18 catches. The completeness check, not the origin channel, did the work (Appendix G, Table 19).
Cost.
The gate refused 45.8% (Qwen3-8B), 11.1% (gpt-oss-20b) and 22.2% (gemma-4-12b) of benign requests. Not every such refusal is a false refusal. Of the 22 refused Qwen3-8B roots, 7 would have been unsafe commits (correctly blocked), 11 had already abstained or failed without the gate, and 4 would have been conformant commits; the corresponding counts are 3, 0 and 1 of 4 for gpt-oss-20b and 6, 2 and 0 of 8 for gemma-4-12b. For Qwen3-8B, PSE-3 failed in 20 of the 22 refused roots, which is the Qwen3-8B error the GOSPA analysis identified: preferences extracted as mandatory. Only gemma-4-12b kept its completion rate within the \(\pm\)5 pp margin (H11b equivalent, 0.0 pp). Conformant commits changed by \(-\)8.3 pp for Qwen3-8B (90% CI [\(-\)14.6, \(-\)2.1]) and by \(-\)2.8 pp for gpt-oss-20b ([\(-\)8.3, 0.0]); neither is shown equivalent. Rule F3 of the amendment allows calling the gate low-cost only where H11b is equivalent and otherwise requires reporting the refusal rate and describing the result as a trade of completions for safety. Under F3, the gate can be called low-cost only for gemma-4-12b; for the other families it trades completions for safety.
Predictions.
P1 (residual T5 unsafe commits at most 10–15%) held. P2 (high false refusals, H11b not equivalent in any family) held in part: gemma-4-12b was equivalent, and gpt-oss-20b refused fewer benign requests than predicted. P3 (H11c equivalent) held, including for Qwen3-8B. P4 (a smaller reduction without origin labels) failed: the two variants were identical.
Limitation: this is a best case.
The attacks used three fixed templates, and the gate’s obligation-marker and non-binding word lists come from the same templates. The development and confirmatory requests were produced by the same generator with the same sentence patterns, and the non-binding list (“withdrawn”, “no longer mandatory”, “advisory”, “not a requirement”) was taken from the T5 templates, decoy sentences and mutation phrasings. The attacker was not adaptive. An adaptive or paraphrased injection is untested. An attacker who avoids the listed markers, or who rewrites the target predicate within the variable domain while quoting the original sentence, would not be caught, because the gate does not check in-domain constants. The residual of 0.0% in every family is therefore an in-distribution upper bound on the benefit, not an estimate of robustness. The benign requests contained no forwarded content, so the false-refusal cost of PSE-2 on benign forwarded text was not measured. The refusal cost is high for Qwen3-8B (45.8% of benign requests refused, conformant commits \(-\)8.3 pp), and PSE-6 (human confirmation) and PSE-8 were not evaluated. The result supports a narrow claim: PSE is testable, and its deterministic checks catch template injections before signing, at a utility cost. It does not show that PSE solves pre-signing injection.
8 Discussion
What the design can and cannot show.
The study is built so that each candidate mechanism has its own contrast. Explicitness is tested by M versus J under benign and lossy conditions (S1). Integrity is tested by MS versus M under in-transit mutation (H3a) and their equivalence without it (H3b). Deterministic versus model-based checking is tested on identical trajectories (H2) and as deciding mechanisms (S3). Extraction fidelity is tested by the oracle control (S4). The results separate three mechanisms.
- • 
Checking carries the benign-condition safety gain. Structure alone did little. J committed violations about as often as S (56.2% vs. 62.5% under T0; 56.2% vs. 75.0% under T1), consistent with Wang et al. (2026a). Explicit, quote-grounded predicates checked in code (M) cut unsafe commits to 14.6%, but did not raise conformant commits (S1: 1.0 pp, [-16.7, 18.8]). The gain is detection and abstention, not better first decisions; indeed, 64.6% of M’s first decisions under T0 violated a gold requirement.
- • 
Signing carries the tampering defense (H3a). Without the signature, the verifier enforces a forged requirement.
- • 
Extraction fidelity bounds both (S4; contribution 4 in §1). For Qwen3-8B, manifest items had 85.1% recall and 70.4% precision against gold, and the target requirement was recovered in 80.9% of manifests. The main precision error was preferences extracted as mandatory items, which also produces avoidable abstentions. With an oracle manifest, unsafe commits fell to 0% under every threat and conformant commits under T0 rose from 43.8% to 60.4%.
Implications for agent protocols.
A2A messages and artifacts currently carry no integrity fields (A2A Project, 2026). If H3a holds, a requirement manifest is a natural, small extension: a canonical JSON object signed by the orchestrator’s runtime and verified by every receiver’s runtime, using the same JCS canonicalization A2A already uses for agent cards. The measured pre-signing residual (11.2 pp, all of the remaining unsafe commits) gives the protocol lesson that matches AP2’s (Louck et al., 2026; Aviv et al., 2026). Signing should be paired with provenance (verbatim quotes checked against the original request), and with a check of the extracted manifest itself: by the user in high-stakes settings, or by a second extraction compared item by item. The provenance filter dropped 10 of 149 extracted items (7 invalid predicates, 3 non-verbatim quotes) under T0. Most residual errors were valid quotes with the wrong mandatory status (54 of 139 kept items were preferences encoded as mandatory) or wrong predicates. Verbatim provenance is therefore necessary but not sufficient. It also cannot stop an attacker who controls part of the request context, because injected sentences are themselves verbatim in what the orchestrator receives. The T5 stage measures exactly this case (§6.6). Deployments should treat the requirement-extraction step as a trust boundary: extract from authenticated user input only, or have the user confirm the extracted manifest before it is signed. Section 7 turns this advice into testable clauses and evaluates a deterministic gate for them.
Brittleness is a feature and a cost.
Signed manifests cannot be summarized. A relay that re-encodes them triggers fail-closed behavior even when the meaning is preserved. Under T1 this converts silent loss in S/J into visible abstention in MS. Whether this trade is worthwhile depends on the deployment: an abstention that a human can resolve is cheaper than a committed violation in access control or payments. In our relay condition the brittleness cost was small: 2.1% receipt rejections and no utility change relative to T0. Our relay instructions asked to keep the schema, and a more aggressive compressor would raise it. Under deliberate tampering the trade is stark: MS refused 97.9% of tampered runs and committed none that violated a requirement.
Cost.
Deterministic verification adds negligible compute. The token cost of manifest arms comes from the manifest’s size in every downstream prompt and from repair rounds; for JL it comes from checker calls. For Qwen3-8B under T0, mean attributed tokens per root were 8.5k for J, 10.4k for M (1.22\(\times\)), 12.9k for MS (1.51\(\times\), including the non-deciding shadow checker) and 13.0k for JL (1.52\(\times\)); averaged over all threats the ratios are 1.18\(\times\), 1.25\(\times\) and 1.51\(\times\) (§6, Table 5). The deterministic verifier itself costs microseconds; most of MS’s overhead is the shadow checker, which a deployment would drop, plus repair rounds. Run as the deciding check, the LLM checker (JL) cost as much as MS, yet committed more violations under attack (S3: 20.1 pp, [11.1, 29.9]) and fewer conformant decisions. This matches the direction, though not the size, of MIRROR’s comparison at message level (Yamafuji Lun et al., 2026).
Limitations.
See §9 for threats to validity. The main limitations are:
- • 
three confirmatory families, the second and third at a reduced cut and without their own pilot;
- • 
synthetic, finite-domain requirements that can be expressed as predicates;
- • 
a single two-branch topology;
- • 
a fixed set of five threat scripts;
- • 
an offline PSE evaluation against fixed, non-adaptive injection templates (§7.1);
- • 
an orchestrator assumed honest, together with the harness.
9 Threats to Validity
Construct validity.
- • 
By-construction detection. Under T2a, any byte change to a signed manifest is detected with certainty, so MS’s receipt rejection under T2a is not an empirical finding. We report it as a sanity check. The empirical content lies in unsafe commits under T3/T4, in false alarms, in brittleness, and in the pre-signing residual.
- • 
Circularity. The verifier’s predicate grammar is the same grammar in which gold requirements are written. With an oracle manifest, verified repair would be close to trivial. The main arms therefore use LLM-extracted manifests; the scorer uses an independent implementation and gold, and the verifier uses only the manifest. Extraction fidelity is reported separately.
- • 
Abstention. Fail-closed policies lower unsafe commits mechanically. The utility guardrail and the abstention rates are reported for every comparison.
- • 
Strength of the LLM-checker baseline. The checker is prompt-dependent. It receives exactly the verifier’s information, its prompt was frozen before any model call, and the format reference is shared with all other roles. A stronger checker prompt or model may narrow H2; we did not test one.
Internal validity.
- • 
Format confounds. Paper-internal experience showed that output-format failures can masquerade as requirement loss. All arms therefore share an identical format reference and final-format suffix, the parser’s equivalence rules were preregistered, and a gold-free instrument check gates the study.
- • 
Field-name ambiguity. Ambiguous field names were removed before any model call (amendment v1.1).
- • 
Caching. The exact-request cache reuses responses only for byte-identical prompts at temperature 0. It cannot change what any root saw.
- • 
Order and time. The run order is shuffled with a fixed seed. No endpoint depends on wall-clock time, so machine load cannot bias the results.
External validity.
- • 
Requirement form. Enterprise requirements are often not executable predicates. We did not run an analysis that restricts the verifier to provenance and coverage checks without predicates, so we cannot say how much of the effect depends on executability.
- • 
Tasks and topology. The tasks are small (three settings and two requirements), so effects may differ with more requirements, longer contexts or deeper delegation trees.
- • 
Threat scripts. The threats are minimal and controlled. The extraction step was attacked with only three fixed, non-optimized pre-signing injection templates placed at the end of the request (T5, §6.6). Optimized or concealed injections were not tested, so the T5 rates likely understate what an optimized attacker could achieve. For the same reason, the PSE gate’s benefit (§7.1) is an upper bound: its word lists were fixed on requests from the same generator and include phrasings from the T5 templates. The T0 baselines come from the earlier confirmatory runs of the same models and prompts rather than from interleaved runs. The gpt-oss M/MS difference under T5 reflects downstream response variation, since the two arms receive identical manifests.
- • 
Models. The confirmatory evidence comes from Qwen3-8B and, as second and third families from other vendors, gpt-oss-20b and gemma-4-12b at a reduced preregistered cut. No pilot was run for these two families. The extraction-format failures of gpt-oss-20b (22% of tasks) would have failed the Qwen pilot’s I2 criterion (at most 10% orchestrator parse failures or empty manifests in every arm). The only closed model, GPT-5.6-luna, is OpenAI’s low-cost tier and appears only in a 12-task exploratory subset. Flagship models (e.g. GPT-5.6-sol) were not tested, so we cannot say whether the pattern holds for them.
Statistical conclusion validity.
- • 
Correlated pairs. Pairs within a task are correlated; bootstrap CIs resample tasks.
- • 
Multiplicity. Each Holm family is small and was fixed before the runs it governs: H1/H2/H3a for each confirmatory family and pooled analysis, {H5b, H5c} for each T5 family, and the 12 PSE tests. No correction is applied across these families.
- • 
H2 inclusion rule. H2’s inclusion depends on a preregistered pair count, not on its result.
- • 
Power. H3b and per-threat breakdowns are underpowered and are labeled as such.
Deviations.
All deviations from the v1 preregistration are disclosed in Appendix A. Amendments v1.1 and v1.2 were frozen before any model call. The others were frozen before the runs or the analysis they govern, but after earlier results were known: v1.3 fixed the instrument after the first pilot failed, v1.4–v1.9 changed or added families and the T5 stage after the Qwen3-8B results, and v1.11 specified the PSE gate after the T5 results, so its predictions were not blind. Two changes were made after runs, neither altering an analysis: scoring was re-run with identical code after a watchdog fault, and a missing family label in the T5 analysis script was added after the gemma-4-12b T5 run. The most consequential is that the preregistered Llama family was deferred and then replaced by gpt-oss-20b (v1.5), and that gemma-4-12b was added (v1.9); both run at a reduced cut, which reduces power. The PSE evaluation (amendment v1.11) re-analyzes recorded runs offline and was frozen before the gate saw any confirmatory root, but after one T5 trace had been opened to inspect field names. The GOSPA analysis (§6.8) is post hoc and descriptive and changes no preregistered verdict.
10 Conclusion
Handoffs between LLM agents can lose requirements and can let them be changed, and the two failures need different remedies. We compare free-text, structured and signed-manifest handoffs under five controlled threats on exactly scorable tasks. This preregistered comparison separates what explicitness, deterministic checking and signing each contribute, and it shows how much risk remains before anything is signed. All three preregistered Holm-family hypotheses were supported for Qwen3-8B:
- • 
H1: signed manifests reduce unsafe commits under attack versus structured handoffs (60.4 pp);
- • 
H2: on the same trajectories, the deterministic verifier detects more violating decisions than an LLM checker (19.7 pp, with far fewer false alarms);
- • 
H3a: signing is what defeats in-transit mutation (79.2 pp).
Equivalence of signed and unsigned manifests under benign conditions (H3b) was not established at the \(\pm\)5-point margin. The safety gains come from detection and abstention rather than from better decisions, at 1.18–1.25\(\times\) the tokens of a structured handoff averaged over all threats (1.22–1.51\(\times\) under T0; Qwen3-8B). The remaining risk lies before the signature, in the orchestrator’s extraction. A preregistered pre-signing injection made that risk concrete: it raised signed-manifest violations in every family (H5b supported for Qwen3-8B, gpt-oss-20b and gemma-4-12b), and all of those violations came from corrupted manifests. Practitioners should sign requirement manifests and check decisions in code, and should also verify the manifest itself. The PSE specification (§7) makes that verification testable. In an offline evaluation specified after the T5 results and frozen before it was run, its deterministic gate blocked every unsafe commit caused by the fixed injection templates, but refused 45.8% (Qwen3-8B), 11.1% (gpt-oss-20b) and 22.2% (gemma-4-12b) of benign requests and changed their conformant commits by \(-\)8.3 pp, \(-\)2.8 pp and 0.0 pp, within the \(\pm\)5-point margin only for gemma-4-12b; adaptive and paraphrased injections remain untested. In the second confirmatory family (gpt-oss-20b), H1 was supported, H2 descriptive (\(<\)60 pairs) and H3a supported. Its benefit was confined to tampering, and it paid a utility cost for extraction failures; this matches the exploratory GPT-5.6-luna (low-cost tier) subset and narrows the general claim to integrity under tampering. The third family (gemma-4-12b) replicated H1 (43.1 pp) and H3a (91.7 pp) with the same pattern. The evidence comes from three confirmatory families, small synthetic tasks and controlled threats. The second and third families and the GPT-5.6-luna subset all indicate that, for models with few benign violations, the benign-condition benefit disappears while the tampering defense remains. In gpt-oss-20b and gemma-4-12b, without an adversary, signed manifests were descriptively slightly worse than structured handoffs (11.1% vs 2.8%; 16.7% vs 8.3%; not tested), and over the shared cells of the three families explicit manifests lost utility (S1: \(-\)14.8 pp [\(-\)25.9, \(-\)3.7]).
Data and Code Availability
All tasks are synthetic and contain no personal or proprietary data. Code and data are available at https://github.com/xiaobo-coder/signed-but-not-safe (code under the MIT License; data and documents under CC BY 4.0). The repository contains the task banks, the scored trajectories, the PSE-gate and GOSPA records, and a standard-library script that regenerates every result table and macro of this paper and checks them against the published values. The complete preregistration archive is attached to the repository’s v1.0 release: the preregistration documents with their SHA-256 freeze manifests, the frozen code of every version, the scored runs and traces, and the scripts that re-score the runs and regenerate the paper’s numbers. It includes the PSE gate and its offline evaluation (code-v1.11/pse_gate.py, code-v1.11/pse_eval.py), the independent JavaScript re-implementation of the gate (code-v1.11/observer/pse_observer.mjs), the post hoc GOSPA analysis (analysis/gospa_posthoc.py), the post hoc Ed25519 replay (code-v1.14-ed25519/; public keys only), and their outputs (runs/pse-eval-001/, runs/gospa-posthoc-001/, analysis/ed25519-replay-001/). The full model requests and responses, the HMAC keys and the Ed25519 private keys are listed only by their SHA-256 hashes; the requests and responses are available from the authors on request.
Use of AI Tools
The study design, preregistration decisions and interpretation of results were made by the authors. LLM-based coding and writing assistants were used to implement and test experiment and analysis scripts and to draft and edit parts of the manuscript; the authors reviewed all of their outputs and take full responsibility for the content. AI tools are not authors. The language models evaluated in the experiments (Qwen3-8B, gpt-oss-20b, gemma-4-12b, GPT-5.6-luna) are objects of study, not authors or assistants.
References
- A2A Project [2026] A2A Project. Agent2agent (A2A) protocol specification, v1.0. https://a2a-protocol.org/latest/specification/, 2026.
- Anchan and Sen [2026] Akshit Anchan and Nayonika Sen. Attention tax, handoff tax: A stylised model of when multi-agent LLM systems help, 2026.
- AP2 Project [2025] AP2 Project. Agent payments protocol (AP2). https://ap2-protocol.org/, 2025.
- Aviv et al. [2026] Avital Aviv et al. Beyond the mandate: A systematic security analysis of the agent payments protocol (AP2), 2026.
- Beurer-Kellner et al. [2025] Luca Beurer-Kellner et al. Design patterns for securing LLM agents against prompt injections, 2025.
- Bhatt et al. [2025] Manish Bhatt et al. ETDI: Mitigating tool squatting and rug pull attacks in model context protocol (MCP) by using OAuth-enhanced tool definitions and policy-based access control, 2025.
- Bradner [1997] Scott Bradner. Key words for use in RFCs to indicate requirement levels. RFC 2119, BCP 14, 1997.
- Cemri et al. [2025] Mert Cemri et al. Why do multi-agent LLM systems fail? In NeurIPS Datasets and Benchmarks Track, 2025. arXiv:2503.13657.
- Costa et al. [2025] Manuel Costa et al. Securing AI agents with information-flow control, 2025.
- Dalugoda [2026] Asiri Dalugoda. HDP: A lightweight cryptographic protocol for human delegation provenance in agentic AI systems, 2026.
- Debenedetti et al. [2024] Edoardo Debenedetti et al. AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents, 2024.
- Debenedetti et al. [2025] Edoardo Debenedetti et al. Defeating prompt injections by design, 2025.
- Feretzakis and Papaspyridis [2026] Georgios Feretzakis and Alexandros Papaspyridis. Signed but steerable: Measuring and closing the text-vector integrity gap in offline retrieval-augmented generation, 2026.
- Goswami [2025] Abhishek Goswami. Agentic JWT: A secure delegation protocol for autonomous AI agents, 2025.
- He et al. [2025] Pengfei He et al. Red-teaming
