# Concordance

An [LLM evaluator](evaluators.md#llm-evaluator) can score far more sessions than a person can review.
Before you rely on its scores, you need to know whether it judges sessions the way your reviewers do.
**Concordance** answers this by comparing the evaluator's scores with human annotations from an [annotation queue](../annotations/queues.md).
Concordance calls the evaluator the **judge**.
It shows the **Agreement**: how often the judge and a reviewer give the same score for the same session.

## Use the same criteria for both

Agreement only means something if the judge and the reviewers score the same thing on the same scale.
Write your criteria once: what is checked, the allowed scores, and what each score means.
Then use them in two places:

- In the LLM evaluator's prompt and [output schema](evaluators.md#output-schema).
- In the annotation queue's [schema fields](../annotations/queues.md#schema-fields) and their descriptions.

Give the field the same name and type on both sides, because Concordance compares only matching fields.
The type must be choice or binary.
Integer, float and text fields are not offered for comparison.
To compare a rating, define it as a choice, for example with the options `1` to `5`.
Concordance compares sessions, so the evaluation must use a [session-level dataset](dataset.md#evaluation-levels).
Shared criteria also keep results comparable as you move between automated evaluations and human review.
Shared criteria rule out different instructions as the cause of a disagreement.
The cause can still be the judge, a reviewer's mistake, or unclear criteria.

## Why check agreement

High agreement gives you evidence that the judge applies your criteria the way your reviewers do.
You can then use it at scale with more confidence, for example to run [tag rules](tag_rules.md) or to [score live sessions in real time](../../how-to/evaluations/realtime_llm_judge.md).

Low agreement tells you the judge is not ready.
Read the sessions where the judge and the reviewer disagree to find the cause.
If the judge is wrong, improve the prompt, run the evaluation again, and compare the new agreement.
If the criteria are unclear, rewrite them in both the prompt and the schema field descriptions.
Concordance uses the judge's latest score for each session, so a new run replaces the earlier scores for the sessions in that run.
Change the prompt to meet your target rather than lowering the target.

## Next steps

- [Compare an LLM Judge to Human Annotations](../../how-to/evaluations/compare-judge-to-human.md): run the comparison and read the results.
