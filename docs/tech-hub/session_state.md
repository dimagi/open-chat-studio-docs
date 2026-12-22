# Working with Session State

This page shows how to set, clear and troubleshoot session state.
For what session state is and when to use it, see [Pipeline State](../concepts/pipelines/state.md#session-state).

## Seed session state through the API

To give a session its starting values from your own system, pass `session_data` in an API request.
Authenticate the request with your [API key](api_access.md) in the `X-api-key` header.

| Endpoint | What `session_data` does |
|----------|--------------------------|
| [Start Chat Session](https://www.openchatstudio.com/api/v1/docs/#tag/Chat/operation/chat_start_session) | Sets the state of the new session |
| [Trigger Bot Message](https://www.openchatstudio.com/api/v1/docs/#tag/Channels/operation/trigger_bot_message) | Merges into the state of the participant's session. A key that already exists is overwritten. |

For example, this request starts a chat session with two values:

```bash
curl -X POST https://openchatstudio.com/api/chat/start/ \
  -H "X-api-key: $OCS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "chatbot_id": "<your chatbot ID>",
    "session_data": {"topic": "billing", "step": 1}
  }'
```

The new session's state is:

```json
{"topic": "billing", "step": 1}
```

!!! warning

    Start Chat Session ignores `session_data` if the request is not authenticated.
    The request still succeeds, and the session starts with empty state.

## Set default values in a Python node

Use a [Python node](python_node.md) to set default values when the pipeline has no value yet, such as on the first message of a session.
Put the node before any node that reads the values.

```python
def main(input, **kwargs):
    # TODO(human): set a default of "general" for "topic" and 1 for "step",
    # without overwriting values that the session already has.
    return input
```

## Clear or reset a key

Python node code can't delete a key from session state.
To clear a key, set it to `None`:

```python
def main(input, **kwargs):
    set_session_state_key("topic", None)
    return input
```

The key stays in session state with a null value:

```json
{"topic": null, "step": 1}
```

After this:

- `get_session_state_key("topic")` returns `None`, the same as for a key that was never set.
- `{session_state.topic}` in a prompt shows nothing.

To set a key back to its starting value instead, write that value, for example `set_session_state_key("step", 1)`.

The `remote_context` key is read-only in Python nodes and in [LLM node tools](tools.md#set-session-state-key).

### Remove keys through the API

The [Update Chatbot Session State](https://www.openchatstudio.com/api/v1/docs/#tag/Sessions/operation/session_update_state) endpoint replaces the whole state of a session.
Any key that you leave out of the request is removed.

```bash
curl -X PATCH https://openchatstudio.com/api/sessions/<session ID>/update_state/ \
  -H "X-api-key: $OCS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state": {"step": 1}}'
```

The response shows the new state:

```json
{"success": true, "state": {"step": 1}}
```

To keep the other keys, read the session's current `state` first and include them in your request.
The endpoint rejects an empty `state` object.

To clear everything, [reset the session](../how-to/sessions/reset_sessions.md) instead.
This also starts a new conversation history.

## Why is my session state empty?

A missing value does not cause an error.
It shows as nothing in a prompt, and `get_session_state_key` returns `None`.

| Cause | Fix |
|-------|-----|
| The request that supplied `session_data` was not authenticated | Send your API key with the request |
| A new session started, for example after `/reset` or `"start_new_session": true` | Supply the values again, or use [participant data](../concepts/conversations/participant_data.md) for values that must last across sessions |
| The key name does not match, for example `Topic` and `topic` | Use the same spelling and capitals where you set and read the key |
| An LLM node is expected to save the value, but its [session state tools](tools.md#set-session-state-key) are not enabled | Enable the tools on the node |
| The value was set to `None` | Set the value again |

To see what a session holds, [export the session](../how-to/sessions/export_chat_sessions.md) and check the **Session State** column.

If the empty value is `remote_context`, see [Remote context](prompt_variables.md#remote-context).

## See also

- [Pipeline State](../concepts/pipelines/state.md)
- [Python Node State and Attachments](python_node_state_and_attachments.md)
- [Prompt Variables Reference](prompt_variables.md#nested-data-access)
