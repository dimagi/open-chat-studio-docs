# Set up a real-time LLM-as-a-judge

Set up an LLM-as-a-judge: an [LLM evaluator](../../concepts/evaluations/evaluators.md#llm-evaluator) that scores each new chatbot session as it arrives.
Use it to monitor the quality of a live chatbot without starting evaluation runs by hand.

The setup combines two parts.
A [session-level dataset](../../concepts/evaluations/dataset.md#evaluation-levels) ingests new sessions from a chatbot continuously.
An evaluation then runs the evaluator automatically on each new batch.

For background, see [Evaluations](../../concepts/evaluations/index.md).

## Prerequisites

- A chatbot whose sessions you want to evaluate.
- At least one session with that chatbot, created after you add the rule in Step 2, before you reach Step 5. An evaluation needs a dataset with at least one [dataset item](../../concepts/evaluations/dataset.md).

## Steps

### Step 1: Create a session-level dataset

A real-time judge needs continuous auto-population, which only session-level datasets support.
Create a dataset with the **Session level** evaluation level.
You cannot change the level after creation.
See [Create a dataset](create-a-dataset.md) for the steps.

### Step 2: Add an auto-population rule

Add an auto-population rule to tell OCS which chatbot sessions to add to the dataset.

1. Open the dataset from **Evaluations** > **Datasets**.
2. In the **Auto-population rules** section, click **Add rule**.
3. In **Source experiment**, select the chatbot (the label uses the older term "experiment") whose sessions are considered for ingestion.
4. Optional: in **Filter**, add standard session filters, such as tags, participant, channel and date range, to narrow which sessions are picked up.
   With no filter, every new session from the source chatbot within the lookback window is ingested.
5. Leave **Is enabled** selected, then click **Create rule**.

A dataset can have several rules, for example to combine sessions from multiple chatbots.
See [Auto-Population Rules](../../tech-hub/evaluations/auto_population.md) for the full rules.

!!! note
    A rule ingests only sessions created **after the rule was created**.
    It does not backfill historical sessions.

For how ingestion works once the rule is active, see [Auto-Population Rules](../../tech-hub/evaluations/auto_population.md#how-ingestion-works).

### Step 3: Create a session-level LLM evaluator

[Create an LLM evaluator](create-an-evaluator.md) and set its **Evaluation mode** to **Session**, to match the dataset from Step 1.

Session-level prompts use `{full_history}` for the conversation.
See [Template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) (**Session level** tab) for the full list.

#### Example prompt

```text
You are evaluating a support chatbot conversation. Review the session below and assess:
1. Whether the participant's goal was completed.
2. The overall quality of the responses.

Session transcript:
{full_history}

Respond with the fields defined in the output schema.
```

#### Example output schema

| Column name | Type | Notes |
|---|---|---|
| `goal_completion` | choice | Options: `yes`, `partial`, `no` |
| `quality_score` | integer | Scale of 1–5 |

Define output schema fields that match what the prompt asks for.
See [Output schema field types](create-an-evaluator.md#output-schema-field-types) for the field types.

### Step 4 (optional): Add tag rules to flag results automatically

Use [tag rules](../../concepts/evaluations/tag_rules.md), which apply a tag to a session automatically when an evaluator output field meets a condition.
Use them to find the sessions you need to review without checking every [dataset item](../../concepts/evaluations/dataset.md).
Add them in the **Tag Rules** section of the evaluator form.
See [Add tag rules](add-tag-rules.md) for the steps and the [condition types](add-tag-rules.md#conditions-by-field-type).

Example rules using the output schema from Step 3:

| Output field | Tag name | Condition |
|---|---|---|
| `goal_completion` | `goal-not-met` | equals `no` |
| `quality_score` | `low-quality` | range `1..2` |

With these rules, sessions where the goal was not met, or where quality scored 1 or 2, are tagged after each evaluation run.
[Filter the **All Sessions** screen by tag](../sessions/find_sessions_by_tag.md) to follow up on them first.

### Step 5: Create an evaluation with auto-run turned on

[Create an evaluation](run-an-evaluation.md#create-an-evaluation) with these choices:

- **Dataset**: the dataset from Step 1.
- **Evaluators**: the LLM evaluator from Step 3.
- **Auto-run when new rows are auto-populated**: checked. This makes the judging automatic.

#### What happens after auto-run is turned on

Each time the auto-population rule (Step 2) adds new sessions to the dataset, the evaluation runs automatically on just those dataset items.
These are **delta runs**, and they appear alongside full runs in the runs list.
Sessions you add to the dataset by hand do not start a run.
See [Automatic delta evaluation runs](../../tech-hub/evaluations/auto_population.md#automatic-delta-evaluation-runs) for details.

!!! note "Ongoing cost"
    Auto-run makes LLM calls in the background for every new session.
    This adds to your team's total cost and usage over time, but OCS does not attribute it to the source chatbot or its participants.
    See [Evaluation cost and usage](../../concepts/evaluations/evaluators.md#llm-evaluator) for details.

## Expected outcome

After setup, the pipeline runs end to end.
To confirm:

1. **New sessions appear in the dataset.** When a new session matches the rule's filter, the dataset item count increases within the [polling interval](../../tech-hub/evaluations/auto_population.md#how-ingestion-works).
2. **Delta runs appear in the run table.** Each ingestion cycle that adds sessions produces a delta run.
3. **Tags appear on matching sessions.** If you configured tag rules, use the [**Tags** filter](../sessions/find_sessions_by_tag.md) on the **All Sessions** screen to check.

If sessions are not appearing, verify that the [auto-population rule](../../tech-hub/evaluations/auto_population.md) is still enabled.

## See also

- [Auto-Population Rules](../../tech-hub/evaluations/auto_population.md): how ingestion, the lookback window and automatic delta runs work.
- [Add tag rules](add-tag-rules.md): the steps and condition types for adding a rule.
- [Tag Rules](../../concepts/evaluations/tag_rules.md): why and when to use tag rules.
- [Run an evaluation](run-an-evaluation.md): create, preview and run an evaluation by hand.
- [Compare an LLM judge to human annotations](compare-judge-to-human.md): check the judge against reviewers.
