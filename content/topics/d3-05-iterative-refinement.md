---
id: d3-05
domain: 3
domain-name: Claude Code Configuration & Workflows
weight: 20
title: Iterative Refinement
task-statement: "3.5 Apply iterative refinement techniques for progressive improvement"
scenarios: [2, 4]
---

## Lesson

When Claude's first output is not what you wanted, how you iterate determines how fast it converges. This task statement covers four refinement techniques, and the exam tests picking the right one for the failure described.

The first is showing rather than describing. Concrete input/output examples are the most effective way to communicate an expected transformation — two or three worked pairs beat paragraphs of prose describing the same requirement. Long descriptions of formatting rules get interpreted differently on each run; an example pair pins the pattern down, and the model generalizes from it rather than copying it.

The second is test-driven iteration. Write the test suite first — covering expected behavior, edge cases, and performance requirements — before any implementation exists. Then iterate by running the tests and sharing the specific failures with Claude. A concrete failing assertion is far more actionable feedback than "it doesn't work," and each cycle narrows the gap measurably.

The third is the interview pattern: instead of writing a specification and hoping it is complete, instruct Claude to interview you — asking questions about the task before building. This flips the dynamic and surfaces design considerations you had not thought to specify, such as cache invalidation behavior or rare edge cases, before code is generated rather than after it breaks.

The fourth is a batching decision: when you have several issues to report, do they go in one message or several? The rule follows from whether the issues interact. Multiple interacting issues — where fixing one affects another — belong in a single detailed message so Claude can resolve them holistically instead of whack-a-mole fixes that regress each other. Independent issues can be addressed sequentially.

Scenario questions typically describe a struggling iteration loop — vague prose specs producing inconsistent output, repeated "still broken" feedback, fixes that keep breaking each other — and ask for the technique that repairs it: examples, tests-first, the interview, or batched feedback respectively.

## Key facts

- Concrete input/output examples are the most effective way to communicate expected transformations — provide 2–3 worked pairs rather than prose descriptions.
- Test-driven iteration: write the test suite first, then iterate by sharing specific test failures with Claude.
- Tests written before implementation should cover expected behavior, edge cases, and performance requirements.
- The interview pattern has Claude ask you questions to surface design considerations before building.
- Multiple interacting issues (fixing one affects another) belong in a single detailed message for a holistic fix.
- Fully independent issues can be handled sequentially in separate iterations.
- Feedback should be specific: concrete test cases with example input and expected output, not general complaints.

## Exam traps

- Responding to inconsistent output by writing longer, more detailed prose instructions — the graded answer is adding concrete input/output example pairs instead.
- Feeding interacting bugs to Claude one at a time, so each fix regresses another — interacting issues go in one combined message.
- Writing the implementation first and bolting tests on afterward when the scenario calls for test-driven iteration — the tests come first, and their failures drive the loop.
- Vague iteration feedback ("still wrong, try again") offered as an answer choice — specific failures and expected outputs are what make refinement converge.
