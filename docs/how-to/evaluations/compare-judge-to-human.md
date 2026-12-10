# Compare an LLM Judge to Human Annotations

This guide shows you how to use the **[Concordance](../../concepts/evaluations/concordance.md)** page to compare an evaluation's [LLM evaluator](../../concepts/evaluations/evaluators.md#llm-evaluator) with a human [annotation queue](../../concepts/annotations/queues.md).
The page lists the judge's value and the human's value for each session on a field they share.
It shows how often the two agree and links to the sessions where they differ.

## Prerequisites

- An evaluation on a [session-level dataset](../../concepts/evaluations/dataset.md#evaluation-levels) with at least one completed run.
  Evaluations on message-level datasets are not listed.
- An annotation queue with submitted annotations on sessions.
- A field with the same name and type in the evaluator's [output schema](../../concepts/evaluations/evaluators.md#output-schema) and in the queue's [schema](../../concepts/annotations/queues.md#field-types).
  The type must be **choice** or **binary** on both sides.
- Permission to view evaluations and annotation queues.

## Compare the judge and the human

1. In the left navigation, under **Evaluations**, click **Concordance**.
2. In **Evaluation**, select the evaluation to use as the judge.
3. In **Annotation queue**, select the queue to use as the human reference.
4. Click **Compare**.
5. If the evaluation and queue share more than one field, select one in **Field** and click **Compare** again.
   If they share exactly one field, it is selected for you.
   If they share none, the page shows "No shared categorical fields between this evaluation and queue."

## Read the results

The summary at the top shows four numbers:

| Number | Meaning |
|---|---|
| **Agreement** | The percentage of matched sessions where the judge and human values are the same, with the count, such as `18 / 20 matched`. |
| **Matched** | Sessions that have both a judge value and a human value. |
| **Eval only** | Sessions with a judge value that are waiting for a human annotation. |
| **Human only** | Sessions with a human annotation that the evaluation has not scored. |

The table lists one row per session with the **Judge value**, the **Human value**, and an **Agree** or **Disagree** badge.
Click the session ID to open the session.
The **Eval** link opens the evaluation result, and the **Annotation** link opens the queue item.

Use **Show** to list **Matched only** (the default), **Eval only**, **Human only** or **All** sessions, then click **Compare**.

To download the rows, click **Export CSV**.
The export uses the **Show** filter you last applied with **Compare**.
If you have not applied one, it includes all sessions.

## How values are chosen

- Only the authoritative annotation for each queue item is used.
  In a single-reviewer queue, the submitted annotation is authoritative.
  In a multi-reviewer queue, an item counts only after a reviewer [picks the authoritative annotation](../../concepts/annotations/annotating.md#resolving-multi-reviewer-conflicts).
- Judge values come only from runs of the selected evaluation.
  Results from other evaluations that use the same evaluator are ignored.
- If a session has several judge results or several human annotations, the latest one on each side is used.
- The comparison is per session.
  Annotations on a single message, rather than a session, are not included.
- The page reports agreement only. It does not calculate other statistics such as Cohen's kappa.

## See also

- [Concordance](../../concepts/evaluations/concordance.md): why to compare an LLM judge with human annotations.
- [Evaluations](../../concepts/evaluations/index.md): how evaluations work.
- [Annotation Queues](../../concepts/annotations/queues.md): how queues collect human annotations.
- [Run an Evaluation](run-an-evaluation.md): create a run to compare.
- [Annotate Queue Items](../annotations/annotate-items.md): add the human annotations.
