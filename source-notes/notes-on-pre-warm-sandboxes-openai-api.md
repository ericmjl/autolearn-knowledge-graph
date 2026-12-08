---
type: "source-note"
title: "Notes on: Pre-warm sandboxes | OpenAI API"
raw: "pre-warm-sandboxes-openai-api"
url: "https://developers.openai.com/api/docs/guides/agents-api/environments/prewarmed"
created_at: "2026-12-08T00:01:40Z"
updated_at: "2026-12-08T00:01:40Z"
---

# Notes on: Pre-warm sandboxes | OpenAI API

- Source: [[pre-warm-sandboxes-openai-api]]
- Link: <https://developers.openai.com/api/docs/guides/agents-api/environments/prewarmed>

## What it says

OpenAI's pre-warm environments guide describes preparing an agent workspace (packages, files, setup commands) before a session exists, so the user waits only for the conversation to start. Pre-warming is free, unattached sandboxes expire after 5 minutes, and sharing one environment across up to 128 sessions trades workspace isolation for reuse. Idle compute stops after 20 minutes, and at idle shutdown the environment can suspend with a checkpoint retained 7 days.

## Claims drawn from this source

- **Pre-warming moves setup out of the user wait.** Create an environment with packages, files, and setup commands before creating a session; attach it when a task arrives, and the agent waits only for conversation start, not boot or setup.
- **Pre-warming is free before attachment.** Pre-warming a sandbox is free, including container usage before attachment; after attach, standard container pricing applies, and unattached environments expire after 5 minutes.
- **Setup can still be running when a session attaches.** You can attach an environment while setup is pending; the agent's access to the workspace waits for setup to finish.
- **One environment can serve up to 128 sessions.** Multiple sessions share one environment via the same environment_id; they share files, processes, packages, and configuration, each keeping its own conversation history, and the workspace limit is 128 attached sessions.
- **Idle sharing stops compute on a 20-minute clock.** The first attachment starts a 20-minute idle lifetime; activity in any attached session or through the environment file API extends it, pending work and active turns prevent idle shutdown, and at idle shutdown the environment can enter suspended with a checkpoint retained 7 days.
- **Retries are safe via idempotency keys.** An Idempotency-Key header lets a retry return the original environment's ID with its current state; keys are retained 24 hours, and durable reuse is preferred over creating new environments.
