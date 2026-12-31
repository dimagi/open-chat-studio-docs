# Compare an LLM judge to human annotations

Use the **[Concordance](../../concepts/evaluations/concordance.md)** page to compare an evaluation's [LLM evaluator](../../concepts/evaluations/evaluators.md#llm-evaluator) with a human [annotation queue](../../concepts/annotations/queues.md).
The page lists the judge's score and the reviewer's score for each session on a field they share.
It shows how often the two agree and links to the sessions where they differ.

## Prerequisites

- An evaluation on a [session-level dataset](../../concepts/evaluations/dataset.md#evaluation-levels) with at least one completed run.
  Evaluations on message-level datasets are not listed.
- An annotation queue with submitted annotations on sessions.
  To have reviewers score the same sessions as the judge, [import the evaluation's dataset into the queue](../annotations/create-a-queue.md#import-sessions-from-a-dataset).
- A field with the same name and type in the evaluator's [output schema](create-an-evaluator.md#output-schema-field-types) and in the queue's [schema fields](../../concepts/annotations/queues.md#schema-fields).
  The type must be **choice** or **binary** on both sides.

## Steps

1. In the left navigation, under **Evaluations**, click **Concordance**.
2. In **Evaluation**, select the evaluation to use as the judge.
3. In **Annotation queue**, select the queue to use as the human reference.
4. Click **Compare**.
5. If the evaluation and queue share more than one field, select one in **Field** and click **Compare** again.
   If they share exactly one field, it is selected for you.
   If they share none, the page shows "No shared categorical fields between this evaluation and queue."
   Check the field requirement in the [prerequisites](#prerequisites).

## Expected outcome

The page shows a summary of how often the judge and your reviewers agree, and a table with one row per session.

## Read the results

The summary at the top shows four numbers:

| Number | Meaning |
|---|---|
| **Agreement** | The percentage of matched sessions where the **Judge value** and **Human value** match, with the count, such as `18 / 20 matched`. |
| **Matched** | Sessions that have both a judge score and a reviewer score. |
| **Eval only** | Sessions with a judge score that are waiting for a reviewer's annotation. |
| **Human only** | Sessions with an authoritative annotation that the evaluation has not scored. |

Sessions added to the dataset after you import it into the queue, for example by [auto-population](../../tech-hub/evaluations/auto_population.md), show under **Eval only**.
To add them to the queue, import the dataset again.
Sessions already in the queue are skipped.

The table lists one row per session with the **Judge value**, the **Human value**, and an **Agree** or **Disagree** badge.
Click the session ID to open the session.
The **Eval** link opens the evaluation result, and the **Annotation** link opens the queue item.

Use **Show** to list **Matched only** (the default), **Eval only**, **Human only** or **All** sessions, then click **Compare**.

To download the rows, click **Export CSV**.
The export uses the **Show** filter you last applied with **Compare**.
If you have not applied one, it includes all sessions.

## How scores are chosen

- Only the authoritative annotation for each queue item is used.
  In a single-reviewer queue, the submitted annotation is authoritative.
  In a multi-reviewer queue, an item counts only after a reviewer [marks one annotation as authoritative](../../concepts/annotations/annotating.md#resolving-multi-reviewer-conflicts).
- Judge scores come only from runs of the selected evaluation.
  Scores from other evaluations that use the same evaluator are ignored.
- If a session has several judge scores, for example from several runs, the latest is used.
- The page reports agreement only, not statistics such as Cohen's kappa.

## See also

- [Concordance](../../concepts/evaluations/concordance.md): why to compare an LLM judge with human annotations.
- [Evaluations](../../concepts/evaluations/index.md): how evaluations work.
- [Annotation Queues](../../concepts/annotations/queues.md): how queues collect human annotations.
- [Run an evaluation](run-an-evaluation.md): create a run to compare.
- [Annotate queue items](../annotations/annotate-items.md): add the human annotations.
