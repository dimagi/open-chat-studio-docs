# Add tag rules

Add [tag rules](../../concepts/evaluations/tag_rules.md) to an LLM evaluator.
A tag rule tags a message or session automatically when an evaluator output meets a condition.
You can then find the sessions or messages that need attention without reading every result.

For example, a support chatbot's evaluator might rate each session's goal completion as `yes`, `partial` or `no`.
A rule that tags every `no` session as `goal-not-met` lets your team find those conversations and follow up on them first.

## Prerequisites

- An evaluation whose [dataset items](../../concepts/evaluations/dataset.md) come from [cloning sessions](../../concepts/evaluations/dataset.md#how-datasets-are-created), importing from an annotation queue, or auto-population.
  Dataset items created manually or from a CSV file are not tagged.
  See [Tag Rules](../../concepts/evaluations/tag_rules.md) for why.
- An [LLM evaluator](../../concepts/evaluations/evaluators.md#llm-evaluator) with at least one field in its [output schema](create-an-evaluator.md#output-schema-field-types).
  Python evaluators do not support tag rules.

## Steps

1. Go to **Evaluations** > **Evaluators**.
2. Click the edit icon on the evaluator's row.
3. In the **Tag Rules** section, click **Add tag rule**.
4. Under **Tag**, select an existing tag or type a new name to create one.
5. Under **Field**, choose the output field to test.
   Only fields in the evaluator's output schema are listed.
6. Under **Condition**, choose **Equals** or **Range**, then enter the value, or the **Min** and **Max**.
   See [Conditions by field type](#conditions-by-field-type).
7. Repeat steps 3–6 for each rule you need.
8. Click **Update**.

### Conditions by field type

The **Condition** list stays disabled until you choose a field.

| Output field type | Condition |
|---|---|
| choice | **Equals** one of the field's choices, for example `negative` |
| integer | **Equals** a whole number, or **Range** with whole-number **Min** and **Max** |
| float | **Equals** a number, or **Range** with **Min** and **Max** |
| string | **Equals** a specific value |
| binary | **Equals** one of the field's two labels. **Range** is not available. |

A range includes both ends, and **Min** can't be greater than **Max**.

### Example

These rules suit an output schema with a `goal_completion` choice field and a `quality_score` integer field:

| Tag | Field | Condition |
|---|---|---|
| `goal-not-met` | `goal_completion` | Equals `no` |
| `low-quality` | `quality_score` | Range, **Min** `1` and **Max** `2` |

## Expected outcome

Rules apply from the next run that uses the evaluator.
Existing results are not tagged until you run the evaluation again.

1. [Run the evaluation](run-an-evaluation.md#run-the-evaluation).
   A preview does not apply tags.
2. When the run completes, click **Download results**.
   The **Applied Tags** column lists the tags each dataset item received.

See [How tag rules work](../../concepts/evaluations/tag_rules.md#how-tag-rules-work) for whether each tag is added to a message or a session.

To find the tagged conversations, go to the **All Sessions** screen and use the **Tags** filter.
In message mode the **Tags** column of a matching session can be empty, because the tag is on a message.
See [Find Sessions by Tag](../sessions/find_sessions_by_tag.md).

## Common issues

- **No tags appeared on dataset items added manually, from a CSV file, or edited after cloning.**
  These dataset items have no message or session to tag.
  This is the most common cause of missing tags.
  Use a dataset built by cloning, importing from an annotation queue, or auto-population, and leave cloned items unedited.
- **In message mode, a cloned human message has no tag.**
  A human message with no AI response is not tagged.
- **The Tag Rules section is missing.**
  The evaluator is a [Python evaluator](../../concepts/evaluations/evaluators.md#python-evaluator).
  Only LLM evaluators support tag rules.
- **Add tag rule is disabled.**
  The output schema has no usable field yet.
  Add a choice, integer, float, string or binary field first.
- **A field shows "(add choices to use)" and can't be selected.**
  It is a choice field with no choices.
  Add its choices to the output schema.
- **No tags appeared after a preview.**
  Previews do not apply or remove tags.
  [Run the evaluation](run-an-evaluation.md#run-the-evaluation).
- **No tags appeared after a full run.**
  Either no dataset item met the rule's condition, or the matching dataset items have no linked message or session.
  Check the rule's field and value against the run results.
  See the first entry above for dataset items that cannot be tagged.
- **A failed dataset item has no tag.**
  Failed items are never tagged, and a rule's tag from an earlier run is removed from an item that fails.
  See [Failed messages](run-an-evaluation.md#failed-messages), fix the cause and run again.
- **A tag someone added by hand disappeared.**
  After each run, OCS removes a rule's tag from any dataset item in the run that no longer meets the condition, including tags added by hand.
  See [Tag reconciliation on rerun](../../tech-hub/evaluations/evaluator-reference.md#tag-reconciliation-on-rerun).

## See also

- [Tag Rules](../../concepts/evaluations/tag_rules.md): why and when to use tag rules.
- [Run an evaluation](run-an-evaluation.md): run the evaluation and read the results.
- [Set up a real-time LLM-as-a-judge](realtime_llm_judge.md): use tag rules to flag sessions from a live chatbot.
