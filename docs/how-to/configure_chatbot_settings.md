# Configure Chatbot Settings

This guide covers the settings on a chatbot's **Settings** tab: voice replies, tracing, consent, the seed message, the unavailable message, and file uploads.
These settings apply to the whole chatbot, not to a single [pipeline node](../concepts/pipelines/nodes.md).

The **Settings** tab is on the chatbot's page, next to **Sessions**, **Versions** and **Events**.

## Prerequisites

- For voice replies, your team has a [speech provider](../concepts/team/integrations/speech_providers.md) set up.
- For tracing, your team has a [tracing provider](../concepts/team/integrations/index.md) set up.
- For consent, your team has a [consent form](../concepts/conversations/consent.md).

## Edit the settings

1. Open the chatbot.
2. Select the **Settings** tab.
3. Click **Edit** button.
4. Change the fields you need, then save.

Settings changes apply to the [unreleased version](../concepts/versioning.md#terminology).
They reach participants on the published chatbot after you [publish a new version](../tutorials/versioning_steps.md).

## Set up voice replies

Voice replies work on Telegram, and on WhatsApp and Facebook Messenger when the channel's messaging provider supports voice.
The chatbot sends a voice reply only when a synthetic voice is selected.

1. Open the **Settings** tab and click **Edit**.
2. Under **Speech**, select a **Speech Provider**.
3. Select a **Synthetic voice**.
   The list fills with the voices that work with the selected provider.
4. Set **Response Provider**:
    - **Always**: every reply is sent as a voice message.
    - **Reciprocal**: the chatbot replies with voice only when the participant sends a voice note.
    - **Never**: every reply is sent as text.
5. Optionally, clear **Echo transcript**, which is on by default.
   When it is on, the chatbot sends the participant the text it transcribed from their voice note.
6. Save, then publish a new version.

A participant who sends a voice note on WhatsApp gets a voice reply in the selected voice when **Response Provider** is **Reciprocal**.
If they type a message, they get a text reply.

## Send traces to an external service

1. Open the **Settings** tab and click **Edit**.
2. Under **Tracing**, select a **Trace provider**.
3. Optionally, set **Trace sample rate** to send only a share of conversation turns.
   Leave it blank to use the provider's rate.
4. Save, then publish a new version.

See [Configure Langfuse Trace Sampling](configure_langfuse_trace_sampling.md) for how sampling works.

## Ask for consent

On web chat, participants see the consent form before they start.
On other channels, such as Telegram and WhatsApp, the chatbot sends the form in the chat and waits for the participant to agree.

1. Open the **Settings** tab and click **Edit**.
2. Under **Consent**, select a **Consent form**.
3. For channels other than web chat, select **Conversational consent enabled**.
4. Set a seed message, as described in the next section.
5. Save, then publish a new version.

Without a seed message, the chatbot sends nothing after the participant agrees, until they write a message.
The email channel does not support conversational consent.

## Set a seed message

The seed message is sent to the chatbot as the first message of every new conversation, so the chatbot opens the conversation.
For example, set it to "Introduce yourself and ask how you can help".

1. Open the **Settings** tab and click **Edit**.
2. In **Seed message**, enter the text.
3. Save, then publish a new version.

When conversational consent is on, the seed message is sent after the participant agrees.
If the participant had already written a message, the chatbot answers that message instead.

## Set an unavailable message

Sometimes a chatbot cannot reply, for example when its LLM provider is down or rejects the configured API key.
Participants then get a default error reply: "Sorry, something went wrong while processing your message. Please try again later".

1. Open the **Settings** tab and click **Edit**.
2. In **Unavailable message**, enter the text to send after the default error reply.
   For example, say when to try again or give another way to get help.
3. Save, then publish a new version.

The message is sent on every channel.
Errors the participant can fix, such as an unsupported file type, keep their own message.

## Accept file uploads

File uploads let web chat participants attach files to their messages.

1. Open the **Settings** tab and click **Edit**.
2. Under **Web Chat Features**, select **File uploads enabled**.
3. Save, then publish a new version.

See [Reading participant-uploaded files](workflow_cookbook.md#reading-participant-uploaded-files) for how to use the files in a pipeline.

## Common issues

- **A setting change doesn't reach participants.** Publish a new version of the chatbot.

## See also

- [Archive and Un-archive a Chatbot](archive_a_chatbot.md)
- [Chatbots](../concepts/chatbots/index.md)
- [Tracing](../concepts/tracing.md)
- [Speech Service Providers](../concepts/team/integrations/speech_providers.md)
- [Consent Forms](../concepts/conversations/consent.md)
- [Configure Langfuse Trace Sampling](configure_langfuse_trace_sampling.md)
- [Versioning](../concepts/versioning.md)
