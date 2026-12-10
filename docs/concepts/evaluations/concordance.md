# Concordance

An [LLM evaluator](evaluators.md#llm-evaluator) can score far more sessions than a person can review.
Before you rely on its scores, you need to know whether they match what a human reviewer would say.
**Concordance** answers this by comparing an evaluation's judge scores with human annotations from an [annotation queue](../annotations/queues.md).
It shows the **Agreement**: how often the judge and the human give the same value for the same session.

## Why check agreement

A high agreement gives you evidence that the judge applies your criteria the way your reviewers do.
You can then use it at scale with more confidence, for example to run [tag rules](tag_rules.md) or to [score live sessions in real time](../../how-to/evaluations/realtime_llm_judge.md).

A low agreement tells you the judge is not ready.

## What is compared

Concordance compares one field at a time.
The field must have the same name and type in the evaluator's [output schema](evaluators.md#output-schema) and in the queue's schema.
The comparison is per session, so only evaluations on [session-level datasets](dataset.md#evaluation-levels) can be used.
On the human side, only the [authoritative annotation](../annotations/annotating.md#resolving-multi-reviewer-conflicts) for each queue item counts.

## Next steps

- [Compare an LLM Judge to Human Annotations](../../how-to/evaluations/compare-judge-to-human.md): run the comparison and read the results.
