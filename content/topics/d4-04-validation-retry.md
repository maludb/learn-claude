---
id: d4-04
domain: 4
domain-name: Prompt Engineering & Structured Output
weight: 20
title: Validation, Retry & Feedback Loops
task-statement: "4.4 Implement validation, retry, and feedback loops for extraction quality"
scenarios: [5, 6]
---

## Lesson

Tool-use schemas guarantee well-formed JSON, but they cannot guarantee the *right* JSON — a total in the wrong field or line items that do not add up sail straight through schema enforcement. That is why extraction pipelines need a deterministic validation layer in application code: check the parsed output against business rules and arithmetic, not just structure. The exam expects you to keep the two error classes separate: schema syntax errors are already eliminated by tool use; semantic validation errors are what your own code must catch.

When validation fails, do not retry blindly — rerunning the identical prompt just rolls the dice again. The credited pattern is retry-with-error-feedback: send a follow-up request containing the original document, the failed extraction, and the specific validation errors ("the revenue field says $0, but the document states 4.2 million"). With its own prior output and the exact broken field in context, the model's second-attempt correction rate is very high — better than 90% in practice.

Equally tested is knowing when retries are futile. Retries can fix format, structure, and arithmetic; they can never conjure information that is simply absent from the source. Hammering a missing field with repeated retries burns tokens and eventually pressures the model into hallucinating a value just to end the loop, so fail gracefully or escalate after one or two attempts on missing data. Recognizing the futile-retry situation is itself a scored skill.

Feedback loops can also be designed into the schema. A self-correction pattern extracts the document's `stated_total` while requiring a `calculated_total` from the line items plus a conflict flag, so discrepancies flag themselves during generation. And in review pipelines, adding a `detected_pattern` field to every finding records which code construct triggered it — when developers dismiss findings, you can systematically analyze which patterns generate false positives and refine the prompt or examples accordingly.

## Key facts

- Retry-with-error-feedback: on validation failure, append the specific validation errors to the retry prompt rather than rerunning blind.
- The follow-up request should include the original document, the failed extraction, and the specific errors.
- With its own failed output and the exact error in context, second-attempt correction rates exceed 90% in practice.
- Retries are ineffective when the required information is simply absent from the source — no amount of retrying recovers missing data.
- Persistent retries on missing data waste tokens and can force hallucination; fail gracefully or escalate after one or two attempts.
- Distinguish semantic validation errors (wrong values, unreconciled sums) from schema syntax errors (already eliminated by tool use).
- Self-correction schema design: require `calculated_total` alongside `stated_total` with a conflict flag so discrepancies self-flag.
- Adding `detected_pattern` fields to structured findings enables systematic false-positive analysis and prompt refinement.

## Exam traps

- "Simply retry the request" without appending the validator's specific error — blind retries are a dice roll, not a fix.
- Retrying repeatedly when the source document lacks the information — the credited answer recognizes retry futility and escalates.
- Assuming schema-conformant output means correct output — skipping semantic validation because "the schema guarantees it."
- Reaching for temperature changes or a different model when a validation-feedback loop addresses the root cause.
