---
id: d4-01
domain: 4
domain-name: Prompt Engineering & Structured Output
weight: 20
title: Explicit Review Criteria
task-statement: "4.1 Design prompts with explicit criteria to improve precision and reduce false positives"
scenarios: [5]
---

## Lesson

When an automated reviewer floods pull requests with noise, the instinctive fix is to add qualifiers to the prompt: "be conservative," "only report high-confidence findings," "review carefully." The exam expects you to know that these barely move precision. Adjectives like *conservative* are subjective — the model interprets them differently on every run, and a stylistic quibble can genuinely register as critical depending on what else is in context. The fix that works is replacing every vague qualifier with explicit, categorical criteria: rules with yes-or-no answers. Instead of "flag suspicious comments," write "flag a comment only when the behavior it claims contradicts what the code actually does." Instead of "important issues only," enumerate exactly which categories to report and which to skip, and give each severity level a concrete code example so the model pattern-matches against demonstrations rather than guessing at your intent.

Precision is not cosmetic — false positives destroy developer trust. If a review posts five style nitpicks labeled critical, developers learn to skim past findings, including the real SQL injection sitting at number six. One noisy category undermines confidence in every accurate one. The standard remediation once a category is known to be noisy is to temporarily disable it entirely while you rewrite its criteria: a quieter reviewer that is right rebuilds trust faster than a chatty one that is sometimes right. The same logic applies structurally in CI: fail the pipeline only on categories your output schema names explicitly (security violation, breaking API change), never on free-form "concerns" — an ignored review is worse than no review.

Domain 4.1 questions typically live in the CI/CD review scenario. The stem describes a high false-positive rate; the distractors offer prompt adjectives, confidence thresholds, or extra model runs. The credited answer either defines specific criteria for what to report versus skip, or pulls the noisy category offline until such criteria exist.

## Key facts

- Explicit criteria beat vague instructions — e.g., "flag comments only when claimed behavior contradicts actual code behavior" is testable; "be careful" is not.
- General instructions like "be conservative" or "only report high-confidence findings" fail to improve precision compared to specific categorical criteria.
- High false-positive rates erode developer trust; one noisy category undermines confidence in the accurate ones.
- Write review criteria that explicitly define which issue categories to report and which to skip.
- Temporarily disabling high false-positive categories is a recognized remediation to restore developer trust while criteria are rewritten.
- Define explicit severity criteria with a concrete code example for each severity level.
- Good criteria are mechanically checkable — e.g., "flag any function exceeding 40 lines," "flag any new third-party dependency."
- In CI pipelines, fail builds only on explicitly named finding categories, never on vague concerns.

## Exam traps

- Options that add adjectives ("careful," "thorough," "conservative") to fix false positives — the vague-adjective trap; the credited answer is a list of categorical, checkable rules.
- Confidence thresholds or self-reported confidence scores offered as the precision fix — poorly calibrated and not the root cause.
- Building a second classifier or filtering model to screen findings — over-engineering when rewriting the criteria fixes the root cause.
- Leaving a known-noisy category running while "tuning" it — the exam credits temporarily disabling it to restore trust.
