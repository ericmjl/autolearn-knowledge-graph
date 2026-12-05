---
title: "ACM-Post-Trained"
---

ACM-Post-Trained is a post-training method for agentic context management that teaches a model when to compress context and when to refrain, improving reliability and reducing peak token usage.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct"
- [[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct"

## Relations

- evaluated on [[Entities/Dataset/browsecomp-plus|BrowseComp-Plus]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]])
- evaluated on [[Entities/Dataset/browsecomp-plus|BrowseComp-Plus]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])
- evaluated on [[Entities/Dataset/deepsearchqa|DeepSearchQA]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]])
- evaluated on [[Entities/Dataset/deepsearchqa|DeepSearchQA]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])
- improves on [[Entities/Method/react|ReAct]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]])
- improves on [[Entities/Method/react|ReAct]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])
- contrasts with [[Entities/Tool/gpt-5.5|GPT-5.5]] — "GPT-5.5 rarely invokes context management and makes near-zero calls to both manage_context and query_memory; ACM-Post-Trained achieves the highest frequency of management calls" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
