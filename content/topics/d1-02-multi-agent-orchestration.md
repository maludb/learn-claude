---
id: d1-02
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Multi-Agent Orchestration
task-statement: "1.2 Orchestrate multi-agent systems with coordinator-subagent patterns"
scenarios: [1, 3]
---

## Lesson

When one agent cannot hold everything a task requires, the standard architecture is hub-and-spoke: a single coordinator agent sits at the center and manages a set of specialized subagents. The coordinator does four jobs — it decomposes the task, delegates pieces to subagents, aggregates their results, and evaluates the synthesis for gaps so it can re-delegate and re-synthesize. That last step, the iterative refinement loop, is what separates a robust orchestrator from a one-shot fan-out.

The critical structural rule is that *all* inter-subagent communication routes through the coordinator. Subagents never talk peer-to-peer. Centralizing communication gives you observability (every hand-off is visible at the hub) and a single place to implement error handling and routing. Equally central: each subagent runs with isolated context. A spawned subagent does not inherit the coordinator's conversation history — it starts with its own system prompt plus whatever the coordinator explicitly passes in the invocation. This isolation is a feature, not a limitation: it keeps the coordinator's context lean and keeps each specialist focused on its own slice.

The exam's favorite failure mode here is overly narrow task decomposition. Every subagent can report success while the merged output has major coverage holes, because the coordinator scoped the subtasks too tightly in the first place. When a question describes "all subagents succeeded but the final report is incomplete," the root cause is upstream in the decomposition — not in the subagents. The coordinator should also select subagents dynamically based on query complexity rather than always invoking the full roster, and when one subagent fails partway, retry only that subagent — its siblings may already have produced side effects you must not repeat.

## Key facts

- Hub-and-spoke topology: the coordinator manages all inter-subagent communication, error handling, and routing; subagents do not communicate peer-to-peer.
- Subagents have isolated context — they do not inherit the coordinator's conversation history.
- Coordinator responsibilities: task decomposition, delegation, result aggregation, and dynamic subagent selection based on query complexity.
- Iterative refinement loop: evaluate the synthesized result for gaps, re-delegate targeted subtasks, re-synthesize until coverage is sufficient.
- Overly narrow task decomposition is the signature risk: every subagent succeeds individually while the aggregate output has incomplete coverage.
- Routing all subagent communication through the coordinator provides observability and a single point of error handling.
- Context isolation prevents attention dilution — a subagent doing one focused job is not distracted by dozens of turns of unrelated coordinator history.
- When one subagent fails mid-workflow, retry only the failed subagent; successful siblings may already have committed side effects.

## Exam traps

- Options letting subagents message each other directly are wrong — in the tested coordinator-subagent pattern, everything routes through the hub.
- "The subagents underperformed" as the diagnosis when every subagent reported success but coverage is incomplete — the correct root cause is the coordinator's overly narrow decomposition.
- Blanket retry of all subagents after one failure — wrong because completed subagents may have side effects; the graded answer is a targeted retry of only the failed one.
- Assuming a subagent can see the coordinator's earlier conversation "because it was spawned from it" — context is isolated and only explicitly passed information is available.
