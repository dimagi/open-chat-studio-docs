# Export Chat Sessions

This guide shows you how to download a chatbot's [sessions](../../concepts/conversations/sessions.md) as a CSV file.
The export is a CSV file only.
There is no PDF export.

For example, export last month's sessions to review the conversation details in a spreadsheet.

## Prerequisites

- A chatbot with at least one session.
- A role that can export chat transcripts.
  See [Groups](../../concepts/team/groups.md).

## Export the sessions

1. Open the chatbot and select the **Sessions** tab.
2. Optional: filter the list.
   The export includes only the sessions that match your filters.
   See [Filter Tables with Natural Language](../nl_filter.md).
3. Click **Generate Chat Export**.
4. Select the columns to include.
   **Message ID** and **Message Type** are always included.
5. Click **Generate**.
6. When the progress bar finishes, click **Download export**.
7. Extract the downloaded `.csv.gz` file to get the CSV file.

The CSV file has one row per message.
Rows are in the order the messages were sent, so messages from different sessions are mixed together.
To read one conversation at a time, sort by **Session ID** and then by **Message Date**.
The **Message Type** column shows who sent each message:

- `human`: a message from the [participant](../../concepts/conversations/sessions.md#session-scope).
- `ai`: a reply from the chatbot.

A session created through the API can also have `system` messages, if the request to create it included them.

Session columns, such as **Session [Tags](../../concepts/conversations/tags.md)**, repeat on every row of the session.

!!! note "No export on the All Sessions screen"
    The **All Sessions** screen has no export.
    To export sessions from several chatbots, export each chatbot separately.

## Columns that need explanation

- **Platform**: the [channel](../../concepts/channels.md) the session ran on.
  Most values are the channel's name.
  Some need explanation:
    - `Chat Widget & API`: the chat widget channel.
    - `Web`: a session from the legacy web chat, which the [public link](../../concepts/channels.md#public-link) replaced.
      Older sessions still show this value.
    - `API`: a session started through the API, or a test chat on the chatbot home page.
    - `Evaluations`: a session created by an [evaluation](../../concepts/evaluations/index.md) run.
- **Annotation Queues**: each [annotation queue](../../concepts/annotations/queues.md) the session is in, followed by the session's status in that queue.
  For example, `Safety review (Completed), Tone review (Pending)` means the session is in two queues.
  Its review in the Safety review queue is complete, and its review in the Tone review queue has not started.
  The column comes after **Session Tags**.
  It is available only if you have permission to view annotation queues.
- **Session Comments**: the comments your team added to the session.
  Each comment shows the username and the text, for example `<amina>: "Follow up next week"`.
  Several comments are separated by ` | `.
- **Session State**: the session's [session state](../../concepts/pipelines/state.md#session-state) as JSON, as it is when you export.
- **Participant Remote ID**: the participant's remote ID, next to **Participant Public ID**.
  External systems set remote IDs, so Open Chat Studio neutralizes values that a spreadsheet could read as formulas.
- **Message Comments**: the comments your team added to the message, in the same format as **Session Comments**.
- **Participant Data**: the [participant data](../../concepts/conversations/participant_data.md) at the time of the message, as JSON, not the participant's current data.
  For a participant's message, it is the data before the chatbot replied.
  For a chatbot reply, it is the data after the reply.
  The value is `{}` if no participant data was saved with the message.
- **Moderation Status**: the result of the content moderation check on a participant's message.
  The column is empty for chatbot replies and for messages that were not moderated.
  Otherwise, it shows one of:
    - `passed`: the check found no problem.
    - `flagged`: the check flagged the message.
    - `skipped`: the check did not run, for example because the moderation provider returned an error.

Column positions change with the columns you select and your permissions.
If you process the export with a script, refer to columns by header name rather than by position.

## See also

- [Find and Review Sessions](find_and_review_sessions.md)
- [Tags](../../concepts/conversations/tags.md)
- [Session Status](../../concepts/conversations/session_status.md)
- [Annotation Queues](../../concepts/annotations/queues.md)
- [Filter Tables with Natural Language](../nl_filter.md)
