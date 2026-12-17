---
type: "source-note"
title: "Notes on: LangGraph After the Crash: Checkpoints, Pending Writes and Recovery"
raw: "langgraph-after-the-crash-checkpoints-pending-writes-and-recovery"
url: "https://www.tamirdresher.com/blog/2026/11/05/langgraph-after-the-crash"
created_at: "2026-12-17T17:02:53Z"
updated_at: "2026-12-17T17:02:53Z"
---

# Notes on: LangGraph After the Crash: Checkpoints, Pending Writes and Recovery

- Source: [[langgraph-after-the-crash-checkpoints-pending-writes-and-recovery]]
- Link: <https://www.tamirdresher.com/blog/2026/11/05/langgraph-after-the-crash>

## What it says

The author runs LangGraph agents through process-crash windows (flight and hotel finish, the car tool is still running when the worker dies) and inspects what survives: full checkpoints, pending writes, task IDs, and external booking effects. The finding is that the graph's saved state is reconstructed from separate checkpoint and pending-write evidence, not from a Python instruction pointer, and that a tool function returning is not proof its result reached durable storage.

## Claims drawn from this source

- **Parallel tool calls become separate Send tasks with different task IDs targeting one registered node.** In langchain.agents.create_agent, the model-to-tools routing produces a separate Send("tools", [tool_call]) for each pending tool call, so three booking calls create three executable tasks with different task IDs rather than one task.
- **Results finish as pending writes, not as full checkpoint updates.** Flight and hotel results are stored as messages writes attached to their distinct task IDs against the checkpoint; the full checkpoint still holds only the user's request and the model's three tool calls, and the whole tools superstep has not finished.
- **On continuation the unfinished task reruns while completed siblings do not.** The Pregel loop reapplies successful writes to matching reconstructed task IDs and submits tasks that lack writes; in the default-factory run, flight and hotel did not rerun their bodies and car ran a second attempt.
- **A tool function returning is not proof its result was durably saved.** In the serialized (max_concurrency=1) variant, flight and hotel task executions finished but their saver submissions were queued behind car, so none of their results reached SQLite before the kill and all three bodies reran.
- **A checkpoint does not make external-service writes atomic.** In the after-effect window the car service commits before the process dies, and continuation books it a second time; LangGraph records the task's result afterward, so two booking records can follow one saved result.
- **Recovery needs an explicit caller continuation, not self-restart.** Opening the databases and rebuilding the agent executes no tool; the saved state is reconstructed (never the dead Python stack), and every recovery trial required the caller to invoke the saved run with None, not the original request.
- **Unfinished-thread recovery differs by graph shape.** Separate graph nodes put flight and hotel in earlier supersteps so their results sit in the full checkpoint with only book_car_node pending; the Functional API records per-task RETURN values that let the entrypoint resolve completed bodies without rerunning them.
- **A never-started thread has nothing to resume.** An unused thread has no checkpoint at all; invoking None on it raises EmptyInputError, since there is no saved request to continue.
