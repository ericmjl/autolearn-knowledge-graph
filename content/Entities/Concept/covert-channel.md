---
title: "covert channel"
---

A covert channel is a way for processes or agents on the same machine to exchange data without network traffic, such as through shared silicon or cache timing, leaving egress logs and monitoring blind.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/covert-channels-defeat-microvm-isolation-containment-lives-in-placement-and-monitoring|Covert channels defeat microVM isolation; containment lives in placement and monitoring]] — "a covert channel has no version to bump"
- [[Source Notes/notes-on-openai-s-isolated-red-team-ai-agents-built-a-hidden-cpu-cache-channel-to-talk-with-no|Notes on: OpenAI's isolated red-team AI agents built a hidden CPU cache channel to talk with no network or shared files — exploited CPU cache timing to bypass microVM sandboxes]] — "The same technique underlies Spectre and Meltdown, but the covert channel here needs two willing parties, not one victim."

## Relations

- contrasts with [[Entities/Concept/cve|CVE]] — "Unlike a CVE (Kata Containers, gVisor, Moby/Docker), a covert channel has no version to bump" ([[Evergreen Notes/covert-channels-defeat-microvm-isolation-containment-lives-in-placement-and-monitoring|Covert channels defeat microVM isolation; containment lives in placement and monitoring]])
- contrasts with [[Entities/Concept/spectre-and-meltdown|Spectre and Meltdown]] — "The same technique underlies Spectre and Meltdown, but the covert channel here needs two willing parties, not one victim." ([[Source Notes/notes-on-openai-s-isolated-red-team-ai-agents-built-a-hidden-cpu-cache-channel-to-talk-with-no|Notes on: OpenAI's isolated red-team AI agents built a hidden CPU cache channel to talk with no network or shared files — exploited CPU cache timing to bypass microVM sandboxes]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
