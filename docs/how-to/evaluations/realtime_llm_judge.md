# Set up a real-time LLM-as-a-judge

Set up an LLM-as-a-judge: an [LLM evaluator](../../concepts/evaluations/evaluators.md#llm-evaluator) that scores each new chatbot session as it arrives.
Use it to monitor the quality of a live chatbot without starting evaluation runs by hand.

The setup combines two parts.
A [session-level dataset](../../concepts/evaluations/dataset.md#evaluation-levels) ingests new sessions from a chatbot continuously.
An evaluation then runs the evaluator automatically on each new batch.

For background, see [Evaluations](../../concepts/evaluations/index.md).

## Prerequisites

- A chatbot with at least one active session.

## Step 1: Create a session-level dataset

The dataset holds the sessions that the evaluator scores.
Each [dataset item](../../concepts/evaluations/dataset.md) is a copy of one chatbot session's messages, made when the session is added to the dataset.
Each session is added once, so messages sent after that are not included.

Only session-level datasets support continuous auto-population from a live chatbot.
You cannot change the evaluation level after creation, so choose **Session level** before saving.
See [Create a dataset](create-a-dataset.md) for the steps.

## Step 2: Add an auto-population rule

Add an auto-population rule to tell OCS which chatbot sessions to add to the dataset.
See [Auto-Population Rules](../../tech-hub/evaluations/auto_population.md) for details.

Each rule requires:

- **Source chatbot**: the chatbot whose sessions are considered for ingestion.
- **Filter criteria**: standard session filters, such as tags, participant, channel and date range, that narrow which sessions are picked up.

A dataset can have several rules, for example to combine sessions from multiple chatbots.

!!! note
    A rule ingests only sessions created **after the rule was created**.
    It does not backfill historical sessions.

For how ingestion works once the rule is active, see [Auto-Population Rules](../../tech-hub/evaluations/auto_population.md#how-ingestion-works).

## Step 3: Create a session-level LLM evaluator

[Create an LLM evaluator](create-an-evaluator.md) and set its **Evaluation mode** to **Session**, to match the dataset from Step 1.

Session-level prompts use `{full_history}` for the conversation.
See [Template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) (**Session level** tab) for the full list.

**Example prompt:**

```text
You are evaluating a support chatbot conversation. Review the session below and assess:
1. Whether the participant's goal was completed.
2. The overall quality of the responses.

Session transcript:
{full_history}

Respond with the fields defined in the output schema.
```

**Example output schema:**

| Column name | Type | Notes |
|---|---|---|
| `goal_completion` | choice | Options: `yes`, `partial`, `no` |
| `quality_score` | integer | Scale of 1–5 |

Define output schema fields that match what the prompt asks for.
See [Output schema field types](create-an-evaluator.md#output-schema-field-types) for the field types.

## Step 4 (optional): Add tag rules to flag results automatically

[Tag rules](../../concepts/evaluations/tag_rules.md) apply a tag to a session automatically when an evaluator output field meets a condition.
Use them to find the sessions you need to review without checking every dataset item.
Add them in the **Tag Rules** section of the evaluator form.
See [Add tag rules](add-tag-rules.md) for the steps and the [condition types](add-tag-rules.md#conditions-by-field-type).

Example rules using the output schema from Step 3:

| Output field | Tag name | Condition |
|---|---|---|
| `goal_completion` | `goal-not-met` | equals `no` |
| `quality_score` | `low-quality` | range `1..2` |

With these rules, sessions where the goal was not met, or where quality scored 1 or 2, are tagged after each evaluation run.
[Filter the **All Sessions** screen by tag](../sessions/find_sessions_by_tag.md) to follow up on them first.

## Step 5: Create an evaluation with auto-run turned on

1. Under **Evaluations**, click **Add new**.
   See [Create an evaluation](run-an-evaluation.md#create-an-evaluation) for the full form.
2. Select the dataset from Step 1 as the **Dataset**.
3. Select the LLM evaluator from Step 3 under **Evaluators**.
4. Check **Auto-run when new rows are auto-populated**.
   This makes the judging automatic.
5. Click **Create**.

**What happens after auto-run is turned on:**

Each time the auto-population rule (Step 2) adds new sessions to the dataset, the evaluation runs automatically on just those dataset items.
These are **delta runs**, and they appear alongside full runs in the runs list.
Sessions you add to the dataset by hand do not start a run.
See [Automatic delta evaluation runs](../../tech-hub/evaluations/auto_population.md#automatic-delta-evaluation-runs) for details.

!!! note "Ongoing cost"
    Auto-run makes LLM calls in the background for every new session.
    This adds to your team's total cost and usage over time, but OCS does not attribute it to the source chatbot or its participants.
    See [Evaluation cost and usage](../../concepts/evaluations/evaluators.md#llm-evaluator) for details.

## Verifying it works

After setup, confirm the pipeline is running end to end:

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
