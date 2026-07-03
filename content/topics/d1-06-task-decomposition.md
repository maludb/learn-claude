---
id: d1-06
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Task Decomposition Strategies
task-statement: "1.6 Design task decomposition strategies for complex workflows"
scenarios: [3, 4]
---

## Lesson

Complex workflows get decomposed in one of two ways, and the exam tests whether you can pick the right one for a given scenario. The first is the fixed sequential pipeline, also called prompt chaining: you already know the steps, so you hard-code the sequence and run them in order. A multi-aspect code review is the standard example — analyze each file individually in its own pass, then run a separate cross-file integration pass that looks only at how the pieces connect. Because the sequence is fixed in your orchestration code, no step can be skipped or reordered, which is exactly what you want when the workflow is predictable and every aspect must provably be covered.

The second is dynamic adaptive decomposition: the workflow cannot be scripted in advance because each step's findings determine what to do next. Open-ended investigation is the standard example — "find all hidden dependencies in this legacy module" has no knowable step list up front. Here the agent builds an adaptive plan, generating new subtasks from what each completed step discovers: map the structure, identify what looks important, investigate it, and let those results spawn the next round of subtasks.

The selection rule is simple and directly tested: prompt chaining for predictable multi-aspect work where the steps are known (reviews, audits, fixed report formats); dynamic decomposition for open-ended investigation where the steps emerge from discoveries. Choosing wrong in either direction is a distractor pattern. Bolting an adaptive planner onto a workflow whose steps you could have listed on a napkin is over-engineering and sacrifices the guarantees of a fixed sequence; forcing a rigid pipeline onto genuine exploration blinds the agent to whatever the script's author didn't anticipate.

## Key facts

- Two tested strategies: fixed sequential pipelines (prompt chaining) versus dynamic adaptive decomposition.
- Prompt chaining hard-codes a known step sequence, guaranteeing every step runs in order and nothing is skipped.
- Canonical prompt-chaining example: analyze each file individually, then a separate cross-file integration pass.
- Dynamic adaptive decomposition generates new subtasks from what each step discovers, building the plan as it goes.
- Canonical adaptive example: open-ended investigation such as hunting hidden dependencies in a legacy codebase.
- Selection rule: prompt chaining for predictable multi-aspect reviews; dynamic decomposition for open-ended investigation.
- Decomposition quality drives outcome quality — subtasks scoped too narrowly produce incomplete coverage even when every subtask succeeds.

## Exam traps

- Picking dynamic adaptive decomposition for a workflow whose steps are fully known in advance — over-engineering; the graded answer is the fixed pipeline that guarantees sequence.
- Picking a fixed pipeline for genuinely open-ended investigation — the script can't anticipate what discovery will surface; the graded answer is adaptive decomposition.
- Single-prompt "do the whole review at once" options where the tested pattern is per-file passes plus a distinct integration pass.
- Blaming execution when coverage is incomplete — if every subtask succeeded but the result has holes, the decomposition itself was scoped wrong.
