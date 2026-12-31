# Run an evaluation

Create an evaluation, run it, and read the results.
An evaluation combines a [dataset](../../concepts/evaluations/dataset.md) with one or more [evaluators](../../concepts/evaluations/evaluators.md).
Each run scores the dataset and records the results.

```mermaid
flowchart LR
    create[Create] --> preview{Check a sample?}
    preview -- Yes --> p[Preview: 10 dataset items]
    p --> run
    preview -- No --> run[Run]
    run --> results[Read results]
    results -- Failed messages --> fix[Fix the cause]
    fix --> run
    results -- Looks right --> done[Download]
```

## Prerequisites

- A dataset with at least one [dataset item](../../concepts/evaluations/dataset.md).
  See [Create a dataset](create-a-dataset.md).
- At least one evaluator whose **[Evaluation mode](../../concepts/evaluations/evaluators.md)** matches the dataset's **[Evaluation level](../../concepts/evaluations/dataset.md#evaluation-levels)**.

## Steps

### Create an evaluation

1. Under **Evaluations**, click **Add new**.
2. Select the **Dataset**.
3. Select the **Evaluators** to run.
   Evaluators whose mode does not match the dataset's level are hidden from the list.
   Until you select a dataset, only Message-mode evaluators are shown.
4. Optional: check **Run generation step before evaluation**, then select a **Chatbot** and **Chatbot version**.
   This scores a response your chatbot generates, instead of the one stored in the dataset item.
   Generation is available for message-level datasets only.
5. Optional: check **Auto-run when new rows are auto-populated**.
   See [Set up a real-time LLM-as-a-judge](realtime_llm_judge.md) for how this works and what it costs.
6. Click **Create**.

Use **Edit** on the evaluation to change these later.

### Preview the evaluation

A preview scores a sample of 10 dataset items.
Use it to check your evaluator prompts and output fields before a full run, which makes LLM calls for every dataset item.

1. Open the evaluation from the **Evaluations** list.
2. Click **Preview**.
3. Review the results.
   If they look right, click **Run evaluation (N messages)** on the preview page, where N is the number of dataset items.

Previews are deleted after one day.

### Run the evaluation

1. Open the evaluation from the **Evaluations** list.
2. Click **Run Evaluation**.

The run page opens and shows the run status: **Pending**, **Processing**, **Completed** or **Failed**.

A manual run scores the whole dataset.
The runs list also shows [delta runs](../../tech-hub/evaluations/auto_population.md#automatic-delta-evaluation-runs), which start automatically and score only new dataset items.

## Expected outcome

After you create the evaluation, you return to the **Evaluations** list, where the evaluation now appears.
After a run completes, the run page shows its results and aggregate scores.
See [Read the results](#read-the-results).

## Read the results

When a run completes, the run page shows:

- **Results**: the number of scored dataset items.
- **Failed messages**: shown only when some dataset items failed.
  See [Failed messages](#failed-messages).
- **Cost** and token count, and **Duration**.
  Cost shows **Not recorded** when no usage was recorded for the run.
- **Aggregates**: the aggregate scores for each evaluator output field, such as the mean or the share of each choice.

The results table has one row per dataset item, with a column for each evaluator output field.
Use the filter pills above the table to show only the dataset items with a particular output value.
Click a row to see the details for that dataset item.

### Choose which columns to show

By default, the table shows the dataset item fields that the run's evaluators use: **Dataset Input**, **Dataset Output**, **Generated Response**, or individual context keys.
For LLM evaluators, OCS reads these from the variables in the prompt.
When OCS cannot work out what an evaluator reads, such as for Python evaluators, the table shows **Dataset Input** and **Generated Response**.
**Generated Response** appears in the column menu only when an evaluator reads it or a dataset item has a value for it.

For session evaluations, the **Preview** column (the session history) is hidden by default because it holds a lot of text.
The **Links** column is shown by default.

To change the columns:

1. Click **Columns** next to the filter pills.
2. Choose the columns to show or hide.
   You can show or hide any column, including evaluator output fields and **Cost**.
3. To undo your changes, click **Reset to defaults**.

Your choice is saved for that evaluation in your browser.
It is not shared with other users or browsers.
Filter pills, sorting and pagination keep your column choice.
The row details panel is not affected.

The **Evaluation Runs** page also shows **Trends** across runs and your **Spend** on the evaluation for the last 30 days and for all time.

## Download results

Click **Download results** on a run page to download that run, or **Download Latest Results** on the runs page for the latest results.
OCS prepares large files in the background and shows a download link when they are ready.

The downloaded file has an **Applied Tags** column, which lists the tags that [tag rules](add-tag-rules.md) applied to each dataset item.
The run page does not show tags.

For how cells that start with formula characters are handled, see [Formula characters in exports and uploads](../../tech-hub/evaluations/dataset-structure.md#formula-characters-in-exports-and-uploads).

## Correct results

To update results with values from a CSV file, for example after a human reviews them, open a completed run and click **Edit results**.
Use **Download Template** to get a file in the expected format, edit it, and upload it.
Map each CSV column to an evaluator output, or choose **Skip this column**, then click **Upload Results**.
Existing results are updated and the run's aggregates are recalculated.

## Failed messages

A dataset item fails when the chatbot cannot generate a response or an evaluator cannot return a result for it.
Examples are a provider that has no credit left, a rate limit, or a model that returns no structured output.
OCS labels failed dataset items as **Failed messages**.

1. Click the **Errors** filter pill above the results table to show only the failed dataset items.
2. Open a failed dataset item to see the reason it failed.
3. Fix the cause, then run the evaluation again.

Failed results are left out of the run's scores.
For thresholds, notifications and the CSV error column, see [Failed messages](../../tech-hub/evaluations/index.md#failed-messages).

## Clear run history or delete the evaluation

- **Clear all** on the runs page deletes every run and result, and removes the tags those runs applied through [tag rules](../../concepts/evaluations/tag_rules.md).
  Tags added by hand are kept.
- **Delete** removes the evaluation with all of its runs and results.

!!! warning "Both actions are permanent"
    [Download the results](#download-results) you need first.

Neither action works while a run is pending or processing.
Wait for the run to finish, then try again.

## Common issues

- **An evaluator is missing when creating the evaluation.** Its **Evaluation mode** does not match the dataset's [evaluation level](../../concepts/evaluations/dataset.md#evaluation-levels), or it is [archived](archive-an-evaluator.md).
- **Run Evaluation shows an error.** The evaluation has no evaluators, or all of them are archived.

## See also

- [Create a dataset](create-a-dataset.md)
- [Add tag rules](add-tag-rules.md)
- [Compare an LLM judge to human annotations](compare-judge-to-human.md)
- [Evaluations concepts](../../concepts/evaluations/index.md)
