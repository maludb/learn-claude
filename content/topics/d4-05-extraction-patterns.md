---
id: d4-05
domain: 4
domain-name: Prompt Engineering & Structured Output
weight: 20
title: Batch Processing Strategies
task-statement: "4.5 Design efficient batch processing strategies"
scenarios: [5, 6]
---

## Lesson

The Message Batches API trades latency for cost, and the exam tests whether you know exactly what that trade buys. Three constraints to memorize: batch requests cost 50% less than real-time calls, results arrive within a window of up to 24 hours, and there is no guaranteed latency SLA. That profile fits non-blocking, latency-tolerant work — overnight technical-debt reports, nightly test generation, weekly audits, large document corpora. It is exactly wrong for anything a human is waiting on: a pre-merge check with a developer blocked at the keyboard needs the synchronous API, because "usually fast" is worthless without an SLA. Mixed workloads get routed by urgency — standard reports to batch for the savings, urgent items to real-time.

Two mechanical constraints follow. First, a batch request supports no multi-turn tool calling: it is one turn, prompt in and final answer out, with no way for the model to pause and call back into your environment. Anything the model needs — schemas, reference data, dependencies — must be pre-fetched and injected into the prompt before submission. Second, responses come back asynchronously, so each request carries a `custom_id` field for correlating request/response pairs. That same field drives failure handling: when a batch partially fails, identify the failed items by `custom_id`, fix them programmatically (for example, chunk a document that blew past context limits), and resubmit only those items — never the whole batch.

Deadline arithmetic shows up as a worked question. With a 30-hour SLA and a 24-hour maximum processing window, the longest safe submission interval is every 6 hours — the slack between the two numbers.

Finally, the iterate-then-batch pattern: prompt engineering needs a tight feedback loop, and waiting hours per tweak kills iteration. Refine the prompt on a small sample through the real-time API first, then batch-process the full volume with the optimized prompt.

## Key facts

- Message Batches API: 50% cost savings, up to a 24-hour processing window, no guaranteed latency SLA.
- Batch fits non-blocking, latency-tolerant workloads (overnight reports, weekly audits); use the synchronous API for human-blocking tasks.
- The Batch API does not support multi-turn tool calling within a request — pre-fetch all needed data into the prompt before submission.
- `custom_id` fields correlate batch request/response pairs.
- Handle partial failures by resubmitting only the failed items, identified via `custom_id`.
- SLA arithmetic: a 30-hour deadline minus the 24-hour maximum window means submitting every 6 hours.
- Refine prompts on a small sample via the real-time API before batch-processing the full volume.
- Route mixed workloads by urgency: latency-tolerant items to batch, urgent items to real-time.

## Exam traps

- Moving human-blocking work (like a pre-merge check) to batch because batch jobs are "usually fast" — without an SLA that is disqualifying.
- Resubmitting the entire batch after a partial failure instead of isolating failed items by `custom_id`.
- Answer options referencing invented features, such as a `--batch` CLI flag — spotting nonexistent features eliminates the option instantly.
- Designs assuming the model can call tools mid-request inside a batch — batch is single-turn, fire-and-forget.
