# Archive and Unarchive an Evaluator

Deleting an evaluator that has produced results or aggregates archives it instead of deleting it, so that data is not lost.
An evaluator with no run history is still deleted outright.

## Archive an evaluator

1. Go to **Evaluations** > **Evaluators**.
2. Click the delete icon on the evaluator's row.
3. Read the confirmation dialog, which tells you whether the evaluator will be archived or deleted, then confirm.

Neither archiving nor deleting an evaluator is allowed while a run that uses it is in progress.

## What archiving does

Archived evaluators keep their results, aggregates, and applied tags.
They still show up on the past runs and exports that used them, and you can still open and edit an archived evaluator.
An **Archived** badge marks them in the evaluator list and in the evaluations table.

Archived evaluators are excluded from new work:

- They don't appear in the evaluator picker when you create a new evaluation.
- They are skipped by every new run, including automatic delta runs triggered when new dataset items are added.

The one exception is editing an evaluation that already uses an archived evaluator.
In that case, the picker still shows the evaluation's own archived evaluators, with an *(archived)* suffix on the name.
You can untick one to remove it and still edit the rest of the evaluation.
Archived evaluators that aren't already on the evaluation are not offered.

Running an evaluation whose evaluators are all archived is refused with an error, since it would produce no results.

## Unarchive an evaluator

An archived evaluator cannot be deleted while its results exist, so the **Delete** action is not shown for it.
Use **Unarchive** to restore it instead.

1. Go to **Evaluations** > **Evaluators**.
2. Click **Unarchive** on the archived evaluator's row.

Once unarchived, the evaluator becomes available in the picker again and can be used in new runs.

!!! note
    The **Unarchive** action is only shown to users who have delete permission for evaluators.

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and settings.
- [Copy an Evaluator](copy-an-evaluator.md): reuse an archived evaluator's configuration without unarchiving it.
