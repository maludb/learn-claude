---
id: d1-04
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Workflow Enforcement & Handoffs
task-statement: "1.4 Implement multi-step workflows with enforcement and handoff patterns"
scenarios: [1]
---

## Lesson

Multi-step workflows raise one question the exam returns to constantly: when a step ordering *must* hold, do you enforce it with a prompt or with code? Prompts are probabilistic. Even an emphatic system-prompt instruction like "always verify the customer before processing a refund" carries a non-zero failure rate — production agents have been observed skipping the verification call in a measurable fraction of runs. For style, tone, or formatting, that failure rate is tolerable. For financial operations, security, or compliance, it is not. Deterministic compliance requires programmatic enforcement: hooks and prerequisite gates that physically block a downstream tool call until its prerequisites have completed. The canonical example is blocking `process_refund` until `get_customer` has run and identity is verified — the gate makes the ordering a guarantee rather than a strong suggestion.

The second half of this task statement is handoffs. When an agent escalates to a human, the human usually has no access to the transcript, so a raw dump or a cold start is useless. The tested pattern is a structured handoff protocol: a summary carrying the customer details (customer ID), the diagnosed root cause, the relevant amounts (e.g., refund amount), and a recommended action. The escalation should let the human pick up exactly where the agent stopped.

Finally, real requests often bundle several concerns in one message — a billing question, a shipping complaint, and a refund request together. The correct workflow decomposes the multi-concern request, investigates each concern (in parallel where independent), and then synthesizes one unified resolution. Answering only the first issue and ignoring the rest is a named failure pattern, and so is returning three disconnected answers instead of a coherent single reply.

## Key facts

- Programmatic enforcement (hooks, prerequisite gates) provides deterministic compliance; prompt-based guidance is probabilistic with a non-zero failure rate.
- Rules that must never break — identity verification before financial operations, compliance boundaries — belong in code, not in the prompt.
- Prerequisite gates block downstream tool calls until required steps complete, e.g., block `process_refund` until `get_customer` has verified the customer.
- Prompts remain appropriate for preferences: style, tone, and formatting, where occasional deviation causes no real harm.
- Structured handoff protocols for escalation carry customer details, root cause, and recommended actions so a human can act without transcript access.
- A complete handoff summary includes concrete fields such as customer ID, root cause, refund amount, and a recommendation.
- Multi-concern requests should be decomposed, investigated in parallel where independent, and synthesized into one unified resolution.

## Exam traps

- "Strengthen the prompt" (firmer wording, all-caps, more examples) offered where the scenario demands *guaranteed* compliance — the graded answer is a hook or prerequisite gate.
- Escalation options that hand the human a raw transcript, or nothing at all, instead of a structured summary with customer ID, root cause, and recommended action.
- Workflows that answer only the first issue in a multi-issue message, or return disjointed per-issue replies instead of a synthesized unified resolution.
- Treating "works in 99% of test runs" as sufficient for a financial or security rule — non-zero failure rates are the stated reason prompts alone fail this requirement.
