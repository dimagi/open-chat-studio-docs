# Archive and Unarchive an Evaluator

Archive an evaluator to stop using it in new work while keeping the results of past evaluation runs.
Unarchive it to use it again.

!!! note
    Archiving uses the delete icon (:fontawesome-solid-trash:).
    Deleting an evaluator that has produced results or aggregates archives it instead of deleting it, so that data is not lost.
    An evaluator with no run history is still deleted outright.

## Steps

### Archive an evaluator

1. Go to **Evaluations** > **Evaluators**.
2. Click the delete icon (:fontawesome-solid-trash:) on the evaluator's row.
3. Read the confirmation dialog, which tells you whether the evaluator will be archived or deleted, then confirm.

### Unarchive an evaluator

An archived evaluator cannot be deleted while it has run history, so the delete icon is not shown for it.
Use the **Unarchive** icon (:fontawesome-solid-rotate-left:) to restore it instead.

1. Go to **Evaluations** > **Evaluators**.
2. Click the **Unarchive** icon (:fontawesome-solid-rotate-left:) on the archived evaluator's row.
3. Confirm in the dialog.

## Expected outcome

After you archive an evaluator, it can no longer be used in new work, but the results it produced in past evaluation runs are kept:

- Past evaluation runs still show this evaluator's results, aggregates, and applied [tags](../../concepts/evaluations/tag_rules.md).
- You can still open and edit the evaluator.
- An **Archived** badge marks it in the evaluator list and in the evaluations table.

After you unarchive an evaluator, it becomes available in the picker again and can be used in new runs.

## Common issues

- **"Cannot delete this evaluator while evaluation runs are in progress. Wait for the runs to finish, then try again."**
  A run that uses the evaluator is in progress, which blocks both archiving and deleting.
  Wait for the run to finish, then try again.

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and settings.
- [Copy an Evaluator](copy-an-evaluator.md): reuse an archived evaluator's configuration without unarchiving it.
