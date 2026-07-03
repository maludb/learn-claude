---
id: d3-04
domain: 3
domain-name: Claude Code Configuration & Workflows
weight: 20
title: Plan Mode vs Direct Execution
task-statement: "3.4 Determine when to use plan mode vs direct execution"
scenarios: [2, 4]
---

## Lesson

Claude Code can either start changing files immediately or enter plan mode, where it explores the codebase, maps dependencies, and presents a design without modifying anything until you approve. The exam tests whether you can match the mode to the task — and the signals are stated right in the scenario.

Plan mode is for complex work: large-scale changes spanning many files, tasks with multiple valid approaches, and anything with architectural implications such as service-boundary decisions. The value is safe exploration — Claude can read widely, understand how pieces connect, and commit to a design before a single edit lands. The canonical scenario is restructuring a monolith into microservices across dozens of files: the graded answer is to enter plan mode to explore, understand dependencies, and design before making changes.

Direct execution is for simple, well-scoped changes — the official example is adding a single validation check. A one-file fix with a clear stack trace and minimal blast radius gains nothing from a planning phase; over-planning trivial work is its own mistake.

During plan-mode investigation, discovery is noisy: greps, file reads, and dead ends produce verbose output. The Explore sub-agent exists to isolate that noise — the discovery work runs in a separate context and only concise summaries return, preserving the main context for the architectural decisions the plan actually depends on. When a scenario complains that exploration output is drowning the session, the Explore sub-agent is the mechanism to name.

The modes also combine. A common workflow uses plan mode to investigate and produce an approved design, then direct execution to implement it. That is different from the trap answer "start executing and switch to plan mode if things get complicated": when the requirements already state the complexity — dozens of files, cross-service impacts, competing approaches — the complexity is not hypothetical, and starting outside plan mode is simply the wrong call. Read the scenario for stated scale and ambiguity; they decide the mode before you type anything.

## Key facts

- Plan mode targets complex tasks: large-scale changes, multiple valid approaches, and architectural decisions.
- Direct execution suits simple, well-scoped changes — the official example is adding a single validation check.
- Plan mode enables safe codebase exploration and design before committing to any changes.
- The Explore sub-agent isolates verbose discovery output during investigation, returning only concise summaries to the main context.
- Canonical scenario: monolith-to-microservices restructuring touching dozens of files → enter plan mode to explore, map dependencies, and design first.
- The modes combine: plan mode for investigation and design approval, then direct execution for implementation.
- Selection signals live in the scenario text: stated file counts, architectural scope, and ambiguity all point to plan mode; a clear, contained fix points to direct execution.

## Exam traps

- "Start with direct execution and switch to plan mode if it gets hard" is wrong when the scenario already states the complexity — dozens of files or service boundaries mean plan mode from the start.
- Over-planning in the other direction: forcing plan mode onto a trivial single-file fix wastes effort; well-scoped changes execute directly.
- Letting verbose exploration flood the main session instead of delegating discovery to the Explore sub-agent.
- Treating plan mode and direct execution as mutually exclusive for a whole task — the graded pattern often plans the investigation, then implements directly after approval.
