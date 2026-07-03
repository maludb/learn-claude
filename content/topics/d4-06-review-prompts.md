---
id: d4-06
domain: 4
domain-name: Prompt Engineering & Structured Output
weight: 20
title: Multi-Instance & Multi-Pass Review
task-statement: "4.6 Design multi-instance and multi-pass review architectures"
scenarios: [5]
---

## Lesson

Asking the model that just wrote code to review its own work is structurally weak, and adding "review your work critically" to the prompt does not fix it. The generating session retains the reasoning context from generation — the same attention that produced the logic tends to validate it, so the model grades its own homework and confidently calls flawed code correct. The architectural fix is a second, independent Claude instance that receives the code without any of the generator's reasoning context. Fresh eyes with no stake in the prior decisions catch subtle issues that self-review instructions reliably miss. In CI pipelines this means the review step must run as a separate instance from whatever session generated or modified the code.

The second architecture concern is scale. A single review pass over a large PR — say fourteen files in one prompt — produces inconsistent, sometimes contradictory findings. The cause is attention dilution: with everything competing for attention at once, variables get lost and cross-file connections get hallucinated. Note that a bigger context window does not fix this; fitting more text does not improve attention quality over it. The credited design is multi-pass review: run focused per-file local analysis passes, each in its own instance seeing one file deeply, then a separate cross-file integration pass instructed to look only at data flow and interface boundaries between files. Each pass has a narrow job, so attention stays concentrated.

A related refinement is having verification passes self-report a confidence value alongside each finding, giving downstream tooling a signal for routing and prioritization.

Exam stems for 4.6 describe either a generator confidently approving its own flawed output or a large multi-file review producing contradictory results. Distractors offer self-review instructions, larger context windows, or consensus voting across repeated runs — consensus averaging is specifically wrong because it suppresses the rare-but-real issues that only surface in some runs. The credited answers are an independent reviewing instance and the per-file-plus-integration split.

## Key facts

- A model retains its reasoning context from generation, making it less likely to question its own output — the core self-review limitation.
- Independent review instances without the prior reasoning context are more effective at catching subtle issues than self-review instructions.
- In CI, the session that generated code should not review it — use a fresh, separate instance.
- Multi-pass review: split large reviews into per-file local analysis passes plus a separate cross-file integration pass.
- The multi-pass split fixes attention dilution, the cause of inconsistent and contradictory findings on large PRs.
- A larger context window does not fix attention dilution — capacity is not attention quality.
- Scope the integration pass to cross-file concerns only: data flow and interface boundaries.
- Verification passes can have the model self-report confidence alongside each finding for downstream routing.

## Exam traps

- "Add an instruction telling the model to review its own output critically" — self-review is structurally biased regardless of prompt wording.
- Reviewing a large PR in one pass with a bigger context window — more capacity does not restore attention quality; split the passes instead.
- Consensus voting across repeated review runs — it suppresses the real intermittent catches and is called out as a wrong answer.
