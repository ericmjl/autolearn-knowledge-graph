---
type: "raw-source"
title: "Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation"
url: "https://www.techscience.com/cmc/online/detail/28681"
url_aliases: []
url_sha256: "4e783a6c72cab577"
fetched_at: "2026-12-18T11:01:54Z"
fetch_status: "ok"
added: "2026-12-18T11:01:54Z"
---

# Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation

- What this is: Web page from Tech Science Press, by Hasanur Shishir; Nazmun Nahar; Rahat Azad; Tanjim Mahmud; Mohammad Hossain; Karl Andersson, dated 2026-11-24.
- Topics it supports: [[Retrieval]]
- Why you kept it: How do we validate a union-level sufficiency gate for multi-hop retrieval against human-built multi-hop gold labels?
- Link: <https://www.techscience.com/cmc/online/detail/28681>

---

Open Access
ARTICLE
Sufficiency-Gated Retrieval-Augmented Generation: Reducing Hallucination via Context Adequacy Estimation
                        1 Institute of Information Technology, Noakhali Science and Technology University, Sonapur Road, Noakhali, Bangladesh
2 Department of Software Engineering, Daffodil International University, Dhaka, Bangladesh
3 Department of Computer Science and Engineering, Rangamati Science and Technology University, Rangamati, Bangladesh
4 Department of Computer Science and Engineering, University of Chittagong, Chittagong, Bangladesh
5 Cybersecurity Laboratory, Luleå University of Technology, Skellefteå, Sweden                    
* Corresponding Author: Tanjim Mahmud. Email: [email protected]
Computers, Materials & Continua 2027, 90(1), 91 https://doi.org/10.32604/cmc.2026.088937
Received 11 July 2026; Accepted 22 September 2026; Issue published 24 November 2026
Abstract
Retrieval-Augmented Generation (RAG) ranks passages by their relevance to a question and passes the top ones to the generator whether or not they contain the answer. Relevance, however, does not imply sufficiency: a passage can be on topic and still lack the fact the question asks for. We place a sufficiency gate between retriever and generator that judges whether the retrieved context is adequate and then answers, abstains, or retrieves more, and we compare four scorers built without any sufficiency-labelled training data—a simple heuristic, a single-passage cross-encoder, a set-level cross-encoder that scores the retrieved passages jointly, and the generator itself prompted as a judge—on 500 HotpotQA and 500 MuSiQue multi-hop questions with Flan-T5-Large. An answer is counted as unsupported when no retrieved passage entails it according to a natural language inference model (DeBERTa-large-MNLI) at a threshold fixed once on held-out data. Because abstaining lowers any error count that ignores unanswered questions, we report the unsupported rate among answered questions alongside coverage. Vanilla RAG is unsupported on 26.2% of HotpotQA and 30.8% of MuSiQue answers. At their calibrated operating points the set-level cross-encoder is the best gate on HotpotQA (17.1% unsupported at 57.2% coverage, with 7.0% of sufficient contexts wrongly refused) and the generator-as-judge on MuSiQue (27.0% at 71.0% coverage, none wrongly refused). Only the judge beats a random abstainer matched to its own coverage on both datasets (both ), and only the judge ranks best at every threshold. Reliability is paid for in usefulness: on HotpotQA, Exact Match rises from 32.0% to 43.9% among answered questions but falls from 32.0% to 25.0% when abstentions are scored as wrong. Both cross-encoders identify insufficient context better than the heuristic by the area under the receiver operating characteristic curve, decisively on HotpotQA (0.775 and 0.675 against 0.521) but within the noise on MuSiQue (0.738 and 0.717 against 0.658); by selective risk across all operating points the heuristic is worse than not gating at all. Replacing the retrieved context with the gold supporting passages removes about two thirds of the answer-quality failures and between a third and a half of the unsupported answers, so much of the failure, though not all, originates in retrieval rather than the generator. Repeating the evaluation with Qwen2.5-3B-Instruct shifts the absolute rates but preserves the ordering of the scorers.
Keywords
Cite This Article
This work is licensed under a Creative Commons Attribution 4.0 International License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited.
