---
id: d1-05
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Agent SDK Hooks
task-statement: "1.5 Apply Agent SDK hooks for tool call interception and data normalization"
scenarios: [1]
---

## Lesson

Hooks are code that the Agent SDK runs automatically around tool calls, and they exist to do what prompts cannot: give deterministic guarantees. A prompt instruction is probabilistic — it holds most of the time. A hook is ordinary code that executes on every matching tool call, every time, regardless of what the model decides. The exam's shorthand: hooks give deterministic guarantees, prompts give probabilistic compliance. Whenever a scenario says a behavior is "required," "guaranteed," or "cannot be left to model discretion," the answer involves a hook.

Two hook roles are tested. Interception hooks run *before* a tool executes and can block or redirect the call to enforce compliance rules. The canonical example: compliance requires that refunds over $500 always go to a human. An interception hook inspects the `process_refund` arguments, blocks any call whose amount exceeds $500, and redirects the flow to human escalation. No prompt wording achieves that with certainty; the hook does, because it is code standing between the model's request and the tool's execution.

`PostToolUse` hooks run *after* a tool returns and transform or normalize the result before the model ever sees it. The canonical example is data normalization: three backend systems return timestamps as Unix epochs, ISO 8601 strings, and numeric status codes in incompatible conventions. Rather than making the model reconcile formats on every turn — burning reasoning tokens and inviting subtle conversion mistakes — a `PostToolUse` hook normalizes everything to one canonical format in cheap deterministic code. The model receives clean, consistent data and spends its capacity on the actual task.

The design instinct to internalize: put judgment in the model and invariants in hooks. If a rule must hold on every execution, it belongs in code that runs on every execution.

## Key facts

- Hooks provide deterministic guarantees; prompts provide only probabilistic compliance — the central distinction this task statement tests.
- Interception hooks run before a tool call executes and can block or redirect it to enforce compliance rules.
- Canonical interception example: block any refund over $500 and redirect to human escalation, guaranteed regardless of the prompt.
- `PostToolUse` hooks transform or normalize tool results before the model sees them.
- Canonical normalization example: reconciling Unix timestamps, ISO 8601 dates, and numeric status codes from different backends into one consistent format.
- Normalizing in a hook uses cheap deterministic code instead of model reasoning, saving tokens and preventing conversion errors.
- Rule of thumb: "guaranteed / required / must never happen" → hook; "preferred / usually / stylistic" → prompt.

## Exam traps

- When the stem says compliance must be *guaranteed*, distractors offer stronger prompt wording, few-shot examples, or confidence thresholds — all probabilistic; the answer is a hook.
- Options that normalize inconsistent data formats via prompt instructions ("always convert dates to ISO 8601") instead of a `PostToolUse` hook — probabilistic and token-wasteful.
- Confusing hook timing: interception/blocking happens before tool execution; result transformation happens in `PostToolUse` after the tool returns.
- Believing a 99%-reliable prompt can be tuned to 100% — the exam treats any non-zero failure rate as unacceptable for financial or security rules.
