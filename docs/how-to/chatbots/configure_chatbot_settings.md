# Configure Chatbot Settings

This guide covers the settings on a chatbot's **Settings** tab: voice replies, tracing, consent, the seed message, the unavailable message, and file uploads.
These settings apply to the whole chatbot, not to a single [pipeline node](../../concepts/pipelines/nodes.md).
Use them to control what participants experience and how you monitor conversations.

The **Settings** tab is on the chatbot's page, next to **Sessions**, **Versions** and **Events**.

## Prerequisites

- For voice replies, your team has a [speech provider](../../concepts/team/integrations/speech_providers.md) set up.
- For tracing, your team has a [tracing provider](../../concepts/team/integrations/index.md) set up.

## Steps

1. Open the chatbot.
2. Select the **Settings** tab.
3. Click **Edit**.
4. Change the fields you need, then save.
5. [Publish a new version](../../tutorials/versioning_steps.md) to apply the changes to the published chatbot.

The sections below cover each group of settings.

## Expected outcome

Participants on the published chatbot see your changes after you publish.
Until then, the changes apply only to the [unreleased version](../../concepts/versioning.md#terminology).

## Set up voice replies

Voice replies work on these [channels](../../concepts/channels.md):

- Telegram.
- WhatsApp, through Twilio, Turn.io or Meta Cloud API.
- Facebook Messenger, through Twilio.

Web chat and the [chat widget](../../chat_widget/index.md) don't send voice replies.
The chatbot sends a voice reply only when a synthetic voice is selected.

1. Open the **Settings** tab and click **Edit**.
2. Under **Speech**, select a **Speech Provider**.
   AWS Polly, Intron and MiniMax can't transcribe voice notes, so participants who send one get an error reply.
3. Select a **Synthetic voice**.
   The list fills with the voices that work with the selected provider.
4. Set **Response Provider** (when to reply with voice):
    - **Always**: every reply is sent as a voice message.
    - **Reciprocal**: the chatbot replies with voice only when the participant sends a voice note.
    - **Never**: every reply is sent as text.
5. Optional: clear **Echo transcript**, which is on by default.
   When it is on, the chatbot sends the participant the text it transcribed from their voice note.
6. Save, then publish a new version.

## Send traces to an external service

Builtin [tracing](../../concepts/tracing.md) records every turn with no setup.
Follow these steps only if you also want to send traces to an external provider.

1. Open the **Settings** tab and click **Edit**.
2. Under **Tracing**, select a **Trace provider**.
3. Optional: set **Trace sample rate** to send only a share of conversation turns.
   Leave it blank to use the provider's rate.
4. Save, then publish a new version.

See [Configure Langfuse Trace Sampling](../configure_langfuse_trace_sampling.md) for how sampling works.

## Ask for consent

Use a [consent form](../../concepts/conversations/consent.md) to tell participants how their data is used before they chat.

1. Open the **Settings** tab and click **Edit**.
2. Under **Consent**, select a **Consent form**.
3. For channels other than web chat and email, select **Conversational consent enabled**, and [set a seed message](#set-a-seed-message).
4. Save, then publish a new version.

## Set a seed message

The seed message is sent to the chatbot as the first message of every new conversation, so the chatbot opens the conversation.
For example, set it to "Introduce yourself and ask how you can help".

1. Open the **Settings** tab and click **Edit**.
2. In **Seed message**, enter the text.
3. Save, then publish a new version.

When [conversational consent](#ask-for-consent) is on, the seed message is sent after the participant agrees.
If the participant had already written a message, the chatbot answers that message instead.

## Set an unavailable message

Sometimes a chatbot cannot reply, for example when its LLM provider is down or rejects the configured API key.
Participants then get a default error reply: "Sorry, something went wrong while processing your message. Please try again later".

Configure an unavailable message to send your own text after this default reply.
For example, say when to try again or give another way to get help.

1. Open the **Settings** tab and click **Edit**.
2. In **Unavailable message**, enter the text.
3. Save, then publish a new version.

Messaging channels, such as Telegram and WhatsApp, add your message when the chatbot's setup or its LLM provider fails.
Web chat and the chat widget add it for setup problems, such as a revoked API key.
During a temporary provider outage, they show a generic error without your message.
Errors the participant can fix, such as an unsupported file type, keep their own message.

## Accept file uploads

File uploads let web chat participants attach files to their messages.

1. Open the **Settings** tab and click **Edit**.
2. Under **Web Chat Features**, select **File uploads enabled**.
3. Save, then publish a new version.

See [Reading participant-uploaded files](workflow_cookbook.md#reading-participant-uploaded-files) for how to use the files in a pipeline.

## See also

- [Archive and Un-archive a Chatbot](archive_a_chatbot.md)
- [Chatbots](../../concepts/chatbots/index.md)
- [Channels](../../concepts/channels.md)
- [Consent](../../concepts/conversations/consent.md)
- [Tracing](../../concepts/tracing.md)
- [Speech Service Providers](../../concepts/team/integrations/speech_providers.md)
- [Versioning](../../concepts/versioning.md)
