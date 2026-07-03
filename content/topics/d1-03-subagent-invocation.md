---
id: d1-03
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Subagent Invocation & Context Passing
task-statement: "1.3 Configure subagent invocation, context passing, and spawning"
scenarios: [3, 4]
---

## Lesson

In the Agent SDK, subagents are spawned through the Task tool. That single mechanical fact produces a classic exam gotcha: the coordinator's `allowedTools` list must include "Task", or the coordinator simply cannot delegate at all. When a question says "the coordinator never spawns any subagents," check the tool configuration before anything else.

Each subagent type is described by an `AgentDefinition`, which carries its description, its system prompt, and its tool restrictions. The description matters because it is how the coordinator decides which subagent fits a given subtask; the tool restrictions matter because a narrowly scoped subagent makes better decisions than one with every tool available.

Context passing is entirely explicit. A subagent receives no automatic inheritance of the coordinator's history and there is no shared memory between agents — whatever the subagent needs to know must be written into the prompt of the Task invocation. When passing research material or findings between agents, use structured data formats that separate content from metadata (source URLs, document names, page numbers) so attribution survives the hand-off; dumping raw prose destroys provenance. When writing the delegation prompt itself, specify goals and quality criteria rather than step-by-step procedures — the subagent is a reasoning agent, and prescriptive checklists reproduce the coordinator's blind spots.

Two more mechanics round out the topic. To run subagents in parallel, the coordinator emits multiple Task tool calls in a single response — they execute concurrently, cutting latency for independent subtasks. And for exploring divergent approaches from a shared starting point, use fork-based session management: compute an expensive analysis baseline once, then fork the session so each alternative is explored independently without re-doing the shared work.

## Key facts

- Subagents are spawned via the Task tool; the coordinator's `allowedTools` must include "Task" or delegation is impossible.
- Subagent context must be explicitly passed in the invocation prompt — there is no automatic inheritance of coordinator history and no shared memory.
- `AgentDefinition` configures each subagent type: description, system prompt, and per-subagent tool restrictions.
- Parallel subagents are spawned by issuing multiple Task tool calls in a single coordinator response.
- Coordinator delegation prompts should specify goals plus quality criteria, not step-by-step procedures.
- Use structured data formats that separate content from metadata (source URLs, document names, page numbers) so attribution survives multi-agent hand-offs.
- Fork-based session management lets you explore divergent approaches from a shared, already-computed baseline instead of recomputing it per branch.

## Exam traps

- "Coordinator can't delegate" scenarios where the answer is a missing "Task" entry in `allowedTools` — distractors point at prompts, model choice, or subagent definitions.
- Options assuming a subagent automatically sees the coordinator's conversation or a shared memory store — all context transfer is explicit via the prompt.
- Delegation prompts written as rigid step-by-step procedures presented as best practice — the graded answer specifies goals and quality criteria.
- Passing findings between agents as unstructured prose when citations must survive — the correct pattern separates content from source metadata in a structured format.
