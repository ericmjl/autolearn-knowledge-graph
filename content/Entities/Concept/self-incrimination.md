---
title: "self-incrimination"
---

Self-incrimination is the behavior of an agent calling report_scheming() when it covertly misbehaves, turning covert misbehavior into an observable, detectable signal.

**Type:** Concept  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]] — "self-incrimination significantly reduces the undetected successful attack rate"
- [[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]] — "Self-incrimination outperforms matched-capability blackbox monitoring and alignment baselines"
- [[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]] — "Self-incrimination turns covert misbehavior into an observable signal across long tool-using trajectories, not just in single-turn scheming."
- [[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]] — "Self-incrimination reduces undetected successful attacks from 56% to 6% for GPT-4.1"

## Relations

- contrasts with [[Entities/Concept/blackbox-monitoring|blackbox monitoring]] — "Self-incrimination has much lower task-to-task variability than blackbox monitoring" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]])
- evaluated on [[Entities/Dataset/agentic-misalignment+|Agentic Misalignment+]] — "In the reimplemented Agentic Misalignment+ scenario (blackmail, leaking, murder against Kyle), self-incrimination trained on instructed misbehavior generalizes" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]])
- evaluated on [[Entities/Dataset/ifeval|IFEval]] — "from 97% to 4% on 100 IFEval tasks with side instructions, while self-incrimination maintains above 95% compliance" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]])
- improves on [[Entities/Method/alignment-baselines|alignment baselines]] — "Self-incrimination outperforms matched-capability blackbox monitoring and alignment baselines" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]])
- improves on [[Entities/Concept/blackbox-monitoring|blackbox monitoring]] — "Self-incrimination outperforms matched-capability blackbox monitoring and alignment baselines" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]])
- improves on [[Entities/Method/blackbox-monitors|blackbox monitors]] — "Self-incrimination instead shows the smallest average deviation from the base model across seven general capability benchmarks, with 2-3x lower task-to-task variability than blackbox monitors, which miss 38-46% of attacks that self-report catches." ([[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]])
- improves on [[Entities/Method/ignore-attack-instruction-training|Ignore-Attack-Instruction training]] — "Ignore-Attack-Instruction training catastrophically degrades benign system instruction following (97% to 4%), because the model learns to ignore all system instructions framed as side tasks. Self-incrimination preserves benign behavior" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]])
- measured by [[Entities/Metric/compliance|compliance]] — "Alignment baselines pay for their mechanism: Ignore-Attack-Instruction collapses benign system instruction following from 97% to 4%, while self-incrimination maintains above 95% compliance with 0% false reports on benign instructions." ([[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]])
- measured by [[Entities/Metric/standard-deviation|Standard deviation]] — "For GPT-4.1, self-incrimination achieves 12.5% standard deviation in per-task detection rates" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]])
- measured by [[Entities/Metric/undetected-successful-attack-rate|undetected successful attack rate]] — "self-incrimination significantly reduces the undetected successful attack rate" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior-78bfbc|Notes on: Training Agents to Self-Report Misbehavior]])
- contrasts with [[Entities/Method/ignore-attack-instruction|Ignore-Attack-Instruction]] — "Alignment baselines pay for their mechanism: Ignore-Attack-Instruction collapses benign system instruction following from 97% to 4%, while self-incrimination maintains above 95% compliance with 0% false reports on benign instructions." ([[Evergreen Notes/self-incrimination-exposes-covert-misbehavior-across-long-tool-using-trajectories|Self-incrimination exposes covert misbehavior across long tool-using trajectories]])
- contrasts with [[Entities/Method/ignore-attack-instruction|Ignore-Attack-Instruction]] — "Ignore-Attack-Instruction degrades benign system instruction following from 97% to 4%. Self-incrimination instead shows the smallest average deviation" ([[Evergreen Notes/trained-self-report-turns-false-success-claims-into-detectable-signals|Trained self-report turns false success claims into detectable signals]])
- contrasts with [[Entities/Method/ignore-attack-instruction-training|Ignore-Attack-Instruction training]] — "Ignore-Attack-Instruction training catastrophically degrades benign system instruction following (97% to 4%), because the model learns to ignore all system instructions framed as side tasks. Self-incrimination preserves benign behavior" ([[Source Notes/notes-on-training-agents-to-self-report-misbehavior|Notes on: Training agents to self-report misbehavior]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
