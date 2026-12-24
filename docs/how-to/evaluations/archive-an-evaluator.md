# Archive and Unarchive an Evaluator

!!! note
    Archiving uses the delete icon (:fontawesome-solid-trash:).
    Deleting an evaluator that has produced results or aggregates archives it instead of deleting it, so that data is not lost.
    An evaluator with no run history is still deleted outright.

## Archive an evaluator

1. Go to **Evaluations** > **Evaluators**.
2. Click the delete icon (:fontawesome-solid-trash:) on the evaluator's row.
3. Read the confirmation dialog, which tells you whether the evaluator will be archived or deleted, then confirm.

### Expected outcome

The evaluator's setup is retired, but the results it produced in past evaluation runs are kept:

- Past evaluation runs still show this evaluator's results, aggregates, and applied tags.
- You can still open and edit the evaluator.
- An **Archived** badge marks it in the evaluator list and in the evaluations table.

For how archived evaluators behave on an existing evaluation, see [Archived evaluators](../../tech-hub/evaluations/evaluator-reference.md#archived-evaluators).

## Unarchive an evaluator

An archived evaluator cannot be deleted while its results exist, so the delete icon is not shown for it.
Use the **Unarchive** icon (:fontawesome-solid-rotate-left:) to restore it instead.

1. Go to **Evaluations** > **Evaluators**.
2. Click the **Unarchive** icon (:fontawesome-solid-rotate-left:) on the archived evaluator's row.
3. Confirm in the dialog.

### Expected outcome

The evaluator becomes available in the picker again and can be used in new runs.

## Common issues

- **Archiving or deleting is refused.** A run that uses the evaluator is in progress. Try again when the run finishes.

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and settings.
- [Archived evaluators](../../tech-hub/evaluations/evaluator-reference.md#archived-evaluators): how archived evaluators behave on existing evaluations and runs.
- [Copy an Evaluator](copy-an-evaluator.md): reuse an archived evaluator's configuration without unarchiving it.
