# Copy an Evaluator

Copy an evaluator to reuse its configuration as a starting point for a new one.
You can also copy an archived evaluator.
This reuses an archived configuration without changing the archived evaluator's history.

## Prerequisites

- An existing evaluator to copy, active or archived.

## Steps

1. Go to **Evaluations** > **Evaluators**.
2. Click the copy icon (:fontawesome-solid-copy:) on the evaluator's row, between the edit (:fontawesome-solid-pencil:) and delete (:fontawesome-solid-trash:) icons.
3. Edit the copy on the page that opens, then click **Update**.

## Expected outcome

The copy is named `<name> (copy)`.
It has the same [Evaluator type](../../concepts/evaluations/evaluators.md#evaluator-types), prompt, [output schema](../../concepts/evaluations/evaluators.md#output-schema), evaluation mode, provider, model, and [tag rules](../../concepts/evaluations/tag_rules.md) as the original.

The copy starts active and is not used in any evaluation.
Results and aggregates are not copied.

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and settings.
- [Archive and Unarchive an Evaluator](archive-an-evaluator.md): archive an evaluator and keep its results.
