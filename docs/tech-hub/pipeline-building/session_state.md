# Working with Session State

This page lists the ways to set and change session state, and where to look when it is empty.
For what session state is and when to use it, see [Pipeline State](../../concepts/pipelines/state.md#session-state).

## Ways to Set or Change Session State

- **Python node:** read and write keys with `get_session_state_key` and `set_session_state_key`.
  See [Python Node State and Attachments](python_node_state_and_attachments.md#session-state).
- **LLM node tools:** let the chatbot read and write keys during a conversation.
  See [Set session state key](../tools.md#set-session-state-key) and the tools after it.
- **API:** send values with the `session_data` parameter of [Start Chat Session](https://www.openchatstudio.com/api/v1/docs/#tag/Chat/operation/chat_start_session) or [Trigger Bot Message](https://www.openchatstudio.com/api/v1/docs/#tag/Channels/operation/trigger_bot_message).
  Or use the `state` parameter of [Update Chatbot Session State](https://www.openchatstudio.com/api/v1/docs/#tag/Sessions/operation/session_update_state).
  The API docs list the authentication each endpoint accepts and how it combines your values with the existing state.
- **Evaluation datasets:** enter session state when you [create a dataset](../../how-to/evaluations/create-a-dataset.md).

## Set Default Values in a Python Node

Use a [Python node](../python_node.md) to set default values when the pipeline has no value yet, such as on the first message of a session.
Put the node before any node that reads the values.

```python
def main(input, **kwargs):
    # TODO(human): set a default of "general" for "topic" and 1 for "step",
    # without overwriting values that the session already has.
    return input
```

## Use Session State in an LLM Node

- **Prompt variable:** write `{session_state.topic}` in the node's prompt to insert the stored value.
  A key that has no value shows nothing.
  See [Nested data access](../prompt_variables.md#nested-data-access) for the syntax.
- **Tool:** enable the [Get session state key](../tools.md#get-session-state-key) tool on the node so the chatbot can look up a value during the conversation.

## Clear or Reset a Key

Python node code can't delete a key from session state.
To clear a key, set it to `None`:

```python
def main(input, **kwargs):
    set_session_state_key("topic", None)
    return input
```

After this, `get_session_state_key("topic")` returns `None`, the same as for a key that was never set.
In a prompt, `{session_state.topic}` shows nothing.

To reset a key to its starting value instead, set it to that value, for example `set_session_state_key("step", 1)`.
The [Set session state key](../tools.md#set-session-state-key) tool can overwrite a key the same way, but it can't set `None`.

To clear all session state, [reset the session](../../how-to/sessions/reset_sessions.md).
This also starts a new conversation history.

## Why Is My Session State Empty?

A missing value does not cause an error in a prompt, and `get_session_state_key` returns `None`.
Check these causes:

| Cause | Where to look |
|-------|---------------|
| The API request that supplied `session_data` was not accepted as authenticated | The authentication methods of the endpoint in the [API docs](https://www.openchatstudio.com/api/v1/docs/) |
| A new session started, for example after `/reset` or [`"start_new_session": true`](../../how-to/sessions/reset_sessions.md#reset-automatically-via-api) | Supply the values again, or use [participant data](../../concepts/conversations/participant_data.md) for values that must last across sessions |
| The key name does not match, for example `Topic` and `topic` | Use the same spelling and capitals where you set and read the key |
| An LLM node is expected to save the value, but its session state tools are not enabled | The tools settings of the [LLM node](../tools.md#set-session-state-key) |
| The value was set to `None` | Set the value again |

To see what a session holds, [export the session](../../how-to/sessions/export_chat_sessions.md) and check the **Session State** column.

If the empty value is `remote_context`, see [Remote context](../prompt_variables.md#remote-context).

## See also

- [Pipeline State](../../concepts/pipelines/state.md) — what state is and where to keep data
- [Python Node State and Attachments](python_node_state_and_attachments.md) — default keys and the functions that read and write state
- [Prompt Variables Reference](../prompt_variables.md#nested-data-access) — insert state into a prompt
