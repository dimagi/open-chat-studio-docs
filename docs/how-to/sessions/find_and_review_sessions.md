# Find and Review Sessions

This guide shows you how to find [sessions](../../concepts/conversations/sessions.md) on the **All Sessions** screen and open them for review.

For example, after you change a chatbot's prompt, filter the list by that chatbot and the last seven days.
You can then open each session and read how the chatbot answered after the change.

## Prerequisites

- A chatbot with at least one session.

## Open a session transcript

1. Select **All Sessions** in the left menu.
2. Filter the list to the sessions you want.
   You can add filter rows by hand or describe the sessions in plain English.
3. Click the **Session Details** button in the session's row.
   Hold **Ctrl** while clicking to open the transcript in a new tab.

The **Session Transcript** opens with the session's messages, its tags and the tags on each message.

## Columns that need explanation

- **Last activity**: when the participant last sent a message.
  Sort by it to see the most recent conversations first.
- **Tags**: tags on the session itself, followed by a tag icon (:fontawesome-solid-tags:).  
  A session whose tags are all on individual messages shows just the icon.
- **Versions**: the published chatbot versions used in the session.
  It is empty if the session only used the working version.
- **State**: how far the session has progressed, for example **Active** or **Awaiting Final Review**.
- **Remote Id**: the participant's remote ID.
  Filter by it to find all sessions of one person.

## Continue a chat

To reply in a session yourself, click the chat icon (:fontawesome-solid-comment:) in the **Actions** column.
The session opens in the chat widget in a popup.
The icon appears only for your own sessions that are not complete.

## Filter by annotation queue

The **Annotation Queues** column shows each [annotation queue](../../concepts/annotations/queues.md) a session is in, as `Queue · Status`.
Use the **Annotation Queue** filter to find sessions by queue membership:

- Select one or more queues to show sessions in any of them.
- Select **Not in any queue** to find sessions nobody has reviewed yet.
  You can combine it with queue names, for example **Not in any queue** and **Safety QA**.
  The filter then shows sessions that match either.
- Use the **excludes** operator to show sessions that match none of your selections.

Saved filters keep working after you rename a queue.
The same filter is in the dataset session pickers and the queue's **Add Sessions** picker.

The column and filter appear only if you have permission to view annotation queues.

The sessions CSV export has a matching **Annotation Queues** column after **Session Tags**, for example `Safety QA (Completed), Tone (Pending)`.
Columns after it move one position to the right, and the column is left out without the permission.
If you process the export with a script, refer to columns by header name rather than by position.

## Export columns

The sessions CSV export has an optional **Participant Remote ID** column next to **Participant Public ID**.
Open Chat Studio neutralizes values in this column that a spreadsheet could read as formulas, because external systems set remote IDs.

## See also

- [Sessions](../../concepts/conversations/sessions.md)
- [Session Status](../../concepts/conversations/session_status.md)
- [Tags](../../concepts/conversations/tags.md)
- [Find Sessions by Tag](find_sessions_by_tag.md)
- [Annotation Queues](../../concepts/annotations/queues.md)
- [Filter Tables with Natural Language](../nl_filter.md)
