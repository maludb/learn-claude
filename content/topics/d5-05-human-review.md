---
id: d5-05
domain: 5
domain-name: Context Management & Reliability
weight: 15
title: Human Review & Confidence Calibration
task-statement: "5.5 Design human review workflows and confidence calibration"
scenarios: [6]
---

## Lesson

Once an extraction pipeline reports high accuracy, the tempting move is to automate the high-confidence lane and stop looking. Domain 5 tests why that instinct fails and what a defensible review workflow looks like.

The first hazard is the aggregate metric. A pipeline can show 97% overall accuracy while performing at 60% on one rare but business-critical document type — the average simply drowns the segment. Before automating anything, validate accuracy broken down by document type and by field, and only automate lanes whose segment-level performance actually holds up.

The second hazard is trusting confidence you never audited. High-confidence extractions still contain errors, and because nobody reviews them, those errors are invisible by construction. The graded remedy is stratified random sampling: continuously pull a random sample from the high-confidence stream and measure its real error rate. This is the only way to detect a new class of confident hallucination after it appears.

Confidence itself must be produced and calibrated at the right granularity. Have the model output field-level confidence scores — not just one score for the whole document, since a document can be 95% trivial fields and one hard, wrong one. Then calibrate the review thresholds against a labeled validation set: a raw score is meaningless until you've measured what error rate each score band actually corresponds to on data with known answers. With calibrated field-level scores, routing becomes mechanical — extractions with low model confidence or ambiguous source content go to human review, and scarce reviewer attention concentrates on historically weak fields and document types instead of being spread uniformly.

Remember the calibration caveat from the escalation topic: self-reported confidence is a poor autonomous decision signal precisely because it is uncalibrated out of the box. The workflow here is what makes confidence usable — labeled data, measured thresholds, segment-level validation, and a permanent audit stream over the lane you automated.

## Key facts

- Aggregate accuracy metrics (e.g., 97% overall) can mask poor performance on specific document types or fields; validate by document type and by field before automating.
- Stratified random sampling of high-confidence extractions measures the true error rate in the lane no human normally reviews.
- Ongoing sampling of the automated lane is what detects novel confident-hallucination patterns after deployment.
- Confidence should be output at field level, not only per document — one wrong hard field hides inside an otherwise easy document.
- Calibrate review thresholds against a labeled validation set; uncalibrated raw scores do not map to known error rates.
- Route extractions with low model confidence or ambiguous source content to human review.
- Prioritize scarce reviewer attention on historically low-confidence fields, weak document types, and contradiction cases.

## Exam traps

- "97% accurate, so auto-approve high-confidence extractions and move on" — the aggregate may hide a failing segment; segment-level validation and continued sampling are the graded answer.
- Reviewing only low-confidence extractions and never auditing the high-confidence stream — errors there are invisible without stratified random sampling.
- Using a single document-level confidence score (or an arbitrary uncalibrated threshold) for routing — field-level scores calibrated on labeled data are required.
- Treating the model's self-reported confidence as trustworthy without calibration — it is a proxy that must be measured against known answers first.
