---
id: d5-02
domain: 5
domain-name: Context Management & Reliability
weight: 15
title: Escalation & Ambiguity Resolution
task-statement: "5.2 Design effective escalation and ambiguity resolution patterns"
scenarios: [1]
---

## Lesson

An agent that never hands off is dangerous, and one that hands off constantly is useless. The exam tests whether you know the three canonical escalation triggers and — just as importantly — the two popular signals that are *not* valid triggers.

Escalate when: (1) the customer explicitly asks for a human — honor it immediately, without attempting one more fix first, because investigating before transferring disrespects the request; (2) policy is ambiguous or silent on the situation — an agent must never invent policy to fill a gap (if the documented policy covers two payment providers and the case involves an undocumented third, that is a handoff, not a judgment call); (3) the agent cannot make meaningful progress.

Do not escalate on negative sentiment or on the model's self-reported confidence. Sentiment does not correlate with case complexity: a furious customer with a simple, in-policy issue should get an acknowledgment of the frustration and a resolution, not a transfer. Self-reported confidence scores are poorly calibrated — models tend to be most overconfident on exactly the hard cases — so a confidence threshold quietly routes the wrong cases both ways.

The diagnostic scenario the official guide uses: an agent achieves 55% first-contact resolution against an 80% target, escalating straightforward cases while attempting complex policy exceptions on its own. The graded fix is to add explicit escalation criteria to the system prompt with few-shot examples demonstrating when to escalate versus resolve autonomously — not a confidence threshold, a classifier, or sentiment analysis.

Ambiguity has its own rule: never guess. If a lookup returns multiple matching customer records, the agent should ask for an additional identifier rather than heuristically picking one (not even the most recently modified). And when escalation happens, hand the human a structured package — customer ID, root cause, what was attempted, recommended action — never a raw transcript and a cold start.

## Key facts

- The three canonical escalation triggers: explicit customer request for a human, policy exceptions or gaps, and inability to make meaningful progress.
- An explicit request for a human is honored immediately; when the issue is within capability but the customer is frustrated, acknowledge the frustration and offer to resolve.
- Sentiment-based escalation and self-reported confidence scores are unreliable proxies — sentiment does not track complexity, and confidence is poorly calibrated.
- Poor escalation calibration (escalating easy cases, attempting hard ones) is fixed with explicit escalation criteria plus few-shot examples in the system prompt.
- When policy is ambiguous or silent on a request, escalate — the agent must not invent policy.
- Multiple matching customer records require asking for an additional identifier, not heuristic selection.
- Escalations should carry a structured handoff (customer ID, root cause, amount, attempted steps, recommended action) rather than a raw transcript.
- Zero records returned from a tool is a valid result, not an error or an automatic escalation trigger.
- The exam weighs confidently answering something that should have escalated as a worse failure than escalating too eagerly.

## Exam traps

- Options that route escalation through a sentiment analyzer or a self-reported confidence threshold — both are named unreliable proxies; the graded answer is explicit criteria with examples.
- "Try to resolve it first, then transfer if that fails" when the customer explicitly asked for a human — immediate handoff is the correct behavior.
- Escalating a frustrated customer whose issue is simple and in-policy — acknowledge and resolve instead.
- Picking one of several matching records by a heuristic such as most-recent activity — the correct move is asking the customer for another identifier.
