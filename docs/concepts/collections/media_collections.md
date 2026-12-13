---
title: Media collections
---

# Media Collections

A media collection is a set of files your chatbot can send to participants during a conversation, such as images, PDFs, video or audio.
Use one when you want the chatbot to share a file, not answer from its contents.
To have the chatbot answer questions from your documents, use an [indexed collection](indexed_collections/index.md) instead.

A collection accepts common document, image, video, audio, web and code files.
See the [full list of file types](../../tech-hub/collections/index.md#media-collection-file-types).

!!! note "Changes take effect on published chatbots immediately"
    Adding, removing, or replacing files in a media collection is reflected in the published chatbot without requiring a republish.
    See [Collections and published chatbots](index.md#collections-and-published-chatbots) for more detail.

## How the chatbot knows when to attach a file

When you upload files to a collection, you add a summary for each file.
When you link the collection to your chatbot, these summaries are included in the prompt.
The chatbot uses them to tell when a file is relevant.
OCS also gives the chatbot a tool to attach files to its responses.

The `{media}` [prompt variable](../prompt_variables.md) sets where in the prompt the summaries appear.
See [an example prompt](../../tech-hub/collections/index.md#media-file-summaries-in-the-prompt).

## How are attachments sent?

Whenever your chatbot references a file, it is sent to the participant as an attachment.
Depending on the channel, attachments are delivered in different ways.

### Web channels

Attachments are directly downloadable by clicking on them.

### Multimedia-unsupported channels

By default, attachments are sent as download links appended to the chatbot’s message.
The participant will see the file name and a corresponding download link at the end of the message.
These channels do not yet support sending multimedia files:

* Telegram
* WhatsApp (Turn.io provider)
* SureAdhere Mobile App
* Facebook Messenger
* Slack

### Multimedia-supported channels

Channels that support sending multimedia files will receive each attachment as a separate message, following the chatbot’s initial response.
A channel may not support a file type, or a file may exceed the size limit.
In either case, a download link is added to the chatbot’s message instead.
These channels support sending multimedia files:

* API — see the [API documentation](https://openchatstudio.com/api/v1/docs/#tag/Channels/operation/new_api_message) for more information
* WhatsApp (Twilio Provider) — consult the [Twilio docs][twilio_docs] for supported file types.
* CommCare Connect — attachments are delivered in the Connect app with the message, not as a separate message.
  Files over 2.5 MB, or beyond 10 files or 15 MB in one reply, are sent as download links.
  See [CommCare Connect attachments](../channels.md#commcare-connect-attachments).

[twilio_docs]: https://www.twilio.com/docs/whatsapp/guidance-whatsapp-media-messages
