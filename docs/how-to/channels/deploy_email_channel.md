# Deploy your chatbot to email

The email channel lets participants interact with your chatbot by sending and receiving emails.
Use it when participants prefer email, or need to send files such as documents.
See [Channels](../../concepts/channels.md) for how it compares with other channels.

## Prerequisites

- The **Email messaging channel for chatbots** feature flag is turned on for your team.
  See [Feature Flags](../../concepts/team/feature_flags.md).
- Sender domains are configured on the server.
  If **Email** is not in the dropdown, ask your administrator.

## Steps

1. Navigate to the **Chatbot** you want to link to email.
2. Click the :material-plus: (plus) icon and select **Email** from the dropdown.
3. Fill in the form:
    - **Email Address**: The inbound address that participants send messages to.
      Incoming emails addressed to this value are routed to this chatbot.
    - **From Address**: Optional. The address that appears in the "From" field of outgoing replies.
      It defaults to the system email.
    - **Default fallback channel**: When enabled, this channel receives inbound emails that match no other email channel address.
      Only one email channel can be the default, across all teams.
4. Click **Create**.

## Expected outcome

The chatbot receives emails sent to the **Email Address** and replies from the **From Address**, or from the system email if you left it blank.

## How routing works

Inbound emails are matched to the correct chatbot in this order:

1. **In-Reply-To header**: if the email replies to a message the chatbot sent, it goes to the same channel and continues that conversation thread.
2. **To address**: if no prior thread is found, the recipient address is matched against configured email channels.
3. **Default channel**: if no address match is found, the email is delivered to the default email channel (if one is configured).

## Thread continuity

Replying to a chatbot email continues the same conversation session.
Sending a fresh email to the channel address starts a new session.

## Customizing the outbound subject

When the chatbot starts a new email thread, the subject line defaults to "New message".
This happens, for example, when you use the [Trigger bot Message](https://www.openchatstudio.com/api/v1/docs/#tag/Channels/operation/trigger_bot_message) API.
To override the subject, set `email_subject` in [session state](../../concepts/pipelines/state.md#session-state) before the email is sent.
You can set it from a pipeline's Python node, or with the `session_data` parameter when triggering the chatbot.
Reply threads always reuse the original subject, so this value does not affect them.

## File attachments

The email channel supports bidirectional file attachments.
For a comparison of file support across all channels, see [channel file support](../../concepts/channels.md#file-support).

### Inbound attachments (participant to chatbot)

Each file a participant emails to the chatbot is saved and made available to the LLM or pipeline as a file record.
Attachments behave like files uploaded through any other channel.
They appear in the `attachments` list in the pipeline's [temporary state](../../tech-hub/pipeline-building/python_node_state_and_attachments.md#attachments) and are passed to the LLM.

The following attachments are rejected automatically:

| Rejection reason | How it appears to the chatbot |
|---|---|
| File exceeds 20 MB | Bracketed note in the message text, e.g. `[Attachment "report.zip" was rejected: file too large (max 20 MB)]` |
| Executable file type (e.g. `.exe`, `.sh`), including Windows executables renamed to another extension | Bracketed note in the message text |
| Content-type mismatch (declared MIME type does not match actual file bytes) | Bracketed note in the message text |

Rejection notes are inserted into the participant's message, so the chatbot can explain the problem in its reply.

### Outbound attachments (chatbot to participant)

Files produced by the pipeline are sent as MIME attachments in the same threaded reply as the chatbot's text.
To attach a file from a Python node, call `add_file_attachment()`.
See the [Python Node documentation](../../tech-hub/python_node.md#python_node.add_file_attachment) for the API reference.

If a file cannot be sent as an attachment, the email body contains a download link for it instead.
This happens when the file exceeds the size limit or is a denylisted type.

## See also

- [Deploy your chatbot to different channels](deploy_to_different_channels.md)
- [Python Node documentation](../../tech-hub/python_node.md)
- [Channels concept](../../concepts/channels.md)
- [Disable a channel](disable_a_channel.md)
