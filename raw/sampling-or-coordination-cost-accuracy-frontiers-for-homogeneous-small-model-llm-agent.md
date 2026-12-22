---
type: "raw-source"
title: "Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows"
url: "https://aipapers.ai/paper/27162806"
url_aliases: []
url_sha256: "e53222870502fd1d"
fetched_at: "2026-12-22T22:02:16Z"
fetch_status: "ok"
added: "2026-12-22T22:02:16Z"
---

# Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows

- What this is: Web page from AIPapers.ai, dated 2026-11-25.
- Topics it supports: [[Agent economics]], [[Agent design patterns]]
- Why you kept it: How does the accuracy-versus-cost frontier shift for multi-agent or long-horizon workflows versus single-agent tasks?
- Link: <https://aipapers.ai/paper/27162806>

---

📄 Abstract
Abstract: Multi-agent workflows such as debate often beat a single LLM call but spend several times the tokens. At the same budget, does coordinating calls beat sampling repeatedly with a majority vote (self-consistency, SC)? For a small language model (Qwen2.5-3B-Instruct, 4-bit, run locally) on GSM8K, MATH, MMLU, MMLU-Pro engineering and HumanEval, it did not: at equal or lower total-token cost, no debate, generator-evaluator or planner-executor workflow was detectably more accurate than the best SC or single-call configuration on any task, and on GSM8K and MATH debate used 3.1 times the tokens of the cheapest SC configuration at least as accurate. On the hardest MATH problems (levels 4 and 5), under a protocol fixed before any SC or coordination accuracy was computed, every workflow scored 5 to 8 points below SC of no greater cost. Four more models on GSM8K and MATH (two Qwen3 thinking models, Phi-4-mini, and Qwen2.5-3B unquantized) gave the same verdict under total and output tokens; the thinking models' long private reasoning made debate cheaper than eight SC samples, though four stayed cheaper. A generated token used 29 to 39 times the measured GPU energy of a prompt token (code, GSM8K), so token totals overstate the energy of workflows that resend transcripts. We release a cost-matched dominance test for any cost unit, give the price ratio at which SC stops being cheaper than debate, and show that identical reruns can move beyond their within-run intervals. Code and logs: https://github.com/Abelo9996/sampling-or-coordination.
            
                
                    
                    
                    
                    
                    
                    
                    
                    
                    
                        
                        
                            
                                 Submitted
                            
                            November 25, 2026
                        
                        
                        
                        
                        
                    
                    
                    
                    
                    
                    
                    
                
            
            
            
            
            
            
            
                 Key Contributions
This study systematically compares multi-agent workflows (debate, generator-evaluator, planner-executor) against self-consistency (SC) for homogeneous SLMs. It finds that at equal or lower token costs, SC often matches or surpasses the accuracy of coordination-based workflows on tasks like GSM8K and MATH, challenging the assumption that complex coordination is always superior.
            
            
            
            
            
                 Business Value
Provides crucial insights for optimizing the cost and performance of AI agent systems, enabling developers to choose the most efficient strategies for achieving desired accuracy levels, particularly with smaller, more accessible models.
