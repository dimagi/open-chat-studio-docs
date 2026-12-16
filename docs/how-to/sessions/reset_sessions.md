---
title: How to reset sessions
---

# How to reset sessions

This guide explains how to end a current chatbot [session](../../concepts/conversations/sessions.md) and start a new one.
Reset a session when a task is finished, or a conversation needs to start over.

When a session is reset:

- The current session is marked as completed.
- A new session is started with a fresh history.

!!! note

    Resetting a session clears the conversation history — the chatbot will have no memory of previous exchanges.
    [Participant data](../../concepts/conversations/participant_data.md) is not removed.

## Before you begin

- Confirm which [channel](../../concepts/channels.md) your chatbot uses — this determines which reset options are available.
- Resets can be triggered [manually](#manual-reset-of-a-session) or [automatically](#reset-sessions-automatically).

## Manual reset of a session

### Participant reset manually from messaging channel

1. As a [participant](../../concepts/conversations/sessions.md#session-scope), view the conversation in the messaging channel.
2. Send `/reset` (case-insensitive) as a text command.
3. Continue chatting to start a fresh session.

This command is available on all channels except **Web** and **Slack**.

### Participant reset manually from the web chat page

1. As a participant, view the OCS's web chat page.
2. Click the **End chat and give feedback** button.
3. Confirm that you want to end the chat.
4. Continue chatting to start a fresh session.

### User reset manually from the OCS Admin UI

When viewing the session detail on the Chatbot Review page, an OCS user with permission to manage sessions has two options:

- **End Session** — ends the current session.
  This does not start a new one.
- **New Session** — ends the current session and starts a new one.
  This option is only available for non-Web channels.

## Reset sessions automatically

For details on how to end sessions from a chatbot see [Ending Sessions from a Chatbot](../../tech-hub/ending_sessions.md)

### Reset automatically via API

Use this when your integration controls when conversations should restart.

 - When using the [Trigger Bot Message](https://openchatstudio.com/api/v1/docs/#tag/Channels/operation/trigger_bot_message) API, you can set `"start_new_session": true`.
   This will end the current session and start a new one before messaging the participant.

## See also

- [Sessions](../../concepts/conversations/sessions.md)
- [Session Status](../../concepts/conversations/session_status.md#pending_review)
- [Find and Review Sessions](find_and_review_sessions.md)
- [Ending Sessions from a Chatbot](../../tech-hub/ending_sessions.md)
