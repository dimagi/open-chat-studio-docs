# Copy an Evaluator

Copy an evaluator to reuse its configuration as a starting point for a new one.
You can also copy an archived evaluator.
This restores a retired configuration without changing the archived evaluator's history.

!!! note
    Copying requires both the add evaluator and change evaluator permissions.
    The copy icon is hidden from users who lack either permission.
    The default groups are not affected by this requirement.

## Steps

1. Go to **Evaluations** > **Evaluators**.
2. Click the copy icon on the evaluator's row, between the edit and delete icons.
3. Edit the copy on the page that opens, then click **Update**.

## Result

The copy is named `<name> (copy)`.
It has the same type, prompt, output schema, evaluation mode, provider, model, and [tag rules](../../concepts/evaluations/tag_rules.md) as the original.

The copy starts active and is not used in any evaluation.
Results and aggregates are not copied.

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and settings.
- [Archive an Evaluator](archive-an-evaluator.md): retire an evaluator and keep its results.
