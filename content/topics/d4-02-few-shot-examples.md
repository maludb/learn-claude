---
id: d4-02
domain: 4
domain-name: Prompt Engineering & Structured Output
weight: 20
title: Few-Shot Prompting
task-statement: "4.2 Apply few-shot prompting to improve output consistency and quality"
scenarios: [5, 6]
---

## Lesson

When detailed written instructions still produce inconsistent output, the exam's answer is almost always few-shot prompting: put a small number of complete, worked input-to-output example pairs directly in the prompt. This is treated as the single most effective technique for getting consistently formatted, actionable results. A couple of demonstrations beat a page of prose because the model learns the underlying pattern from examples and generalizes it, whereas long instructions get re-interpreted slightly differently on every run — same prompt, three different formats. The recommended count is small: roughly two to four targeted examples, with diminishing and eventually negative returns if you keep piling on past about six.

What you demonstrate matters more than how many examples you include. Easy cases teach little; the value is in showing ambiguous and edge cases together with how they should be resolved, ideally with the reasoning spelled out. In a code-review setting, include an example of legacy code that looks alarming but is an accepted, load-bearing pattern — shown deliberately *not* flagged — next to a genuine issue that is flagged. That contrast teaches judgment the model can extend to novel patterns instead of rote matching. In extraction, show several documents with different structures all mapping to the same output format, so structural variation in the source stops causing drift in the output.

Few-shot examples are also a hallucination control. The most important single behavior an example can demonstrate is what to do when information is genuinely absent from the source: output null rather than inventing a value. One demonstrated null case outperforms any paragraph instructing the model not to make things up.

Exam stems for 4.2 usually describe a field that extracts inconsistently or a reviewer that cannot separate acceptable patterns from real problems. Distractors offer temperature adjustments, longer instructions, or a model swap. The credited answer adds two to four complete input/output examples demonstrating the exact desired format and the handling of the tricky cases.

## Key facts

- Few-shot examples are the most effective technique for achieving consistently formatted, actionable output.
- Use roughly 2–4 targeted examples; returns diminish (and can turn negative) beyond about 6.
- Examples should demonstrate ambiguous-case handling, showing the reasoning, not just the answer.
- Few-shot examples enable the model to generalize judgment to novel patterns rather than copy the samples.
- Effective for reducing hallucination in extraction — demonstrate outputting null when the source lacks the information.
- In review tasks, include examples distinguishing acceptable existing patterns from genuine issues.
- In extraction tasks, include examples showing correct extraction from documents with varied structures and formats.
- Examples must show the exact desired output format concretely — demonstrating beats describing.

## Exam traps

- Adjusting temperature to fix inconsistent extraction or formatting — it is a pattern problem, not a sampling problem; the fix is worked examples.
- Writing longer, more detailed instructions instead of adding examples — prose is re-interpreted each run; examples are not.
- Example sets containing only easy, obvious cases — without edge and ambiguous cases the model gains no judgment.
- Treating more examples as strictly better — double-digit example counts over-prompt and can degrade output.
