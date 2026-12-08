# Deploy Your Chatbot with a Public Link

A public link gives your chatbot a hosted chat page that anyone can open — no embedding or website required. See [Public link](../../concepts/channels.md#public-link) for what it is and what participants see.

!!! info "Moving from the legacy web chat?"
    If you shared a `/start/` link or sent email invitations, see [Moving off the legacy web chat](#moving-off-the-legacy-web-chat).

## Prerequisites

- A **published version** of your chatbot. Participants always reach the published version — if you haven't published one yet, they'll see a banner instead of the chat. See [Create & publish versions](../../tutorials/versioning_steps.md).

## Add a public link

1. Navigate to the **Chatbot** you want to share.
2. Click the :material-plus: (plus) icon and select **Public link** from the dropdown.
3. Set a **Welcome message** and, optionally, **Starter questions** for the channel. These greet participants when they open the page.
4. Click **Create**.

The channel dialog then shows your link — something like `https://www.openchatstudio.com/c/<token>/` — with a **copy** button. You can also copy it from the **Copy link** chip next to the channel button on the chatbot's home page.

![Chatbot page showing channels including the Public link and Copy Link chip](../../assets/images/chatbot-channels-with-public-link.png)

Only one public link can be added per chatbot. If you already have one, add its welcome message and starter questions by opening the existing channel instead.

## Share the link

Share the link however you'd like — email, chat, a QR code, and so on. Anyone who opens it can start chatting immediately; they don't need an Open Chat Studio account.

The page shows your chatbot's name and description above the chat, always in light mode regardless of your app theme, and isn't indexed by search engines.

## Regenerate the link

If a link has been shared somewhere you no longer want it to work, open the channel and click **Regenerate link**.

!!! warning "Regenerating revokes the old link immediately"
    The previous link stops working right away, and any conversation still open on it is ended. Anyone who wants to keep chatting needs the new link.

## Turning it off

- **Disable the channel** (the **Enabled** toggle) to pause it without losing its configuration. Participants see a banner instead of the chat, and any conversation still open on the link is ended. Re-enable it later to bring the same link back.
- **Delete the channel** to remove it and its link for good. This also ends any conversation still open on it.

See [Disabling a channel](../../concepts/channels.md#disabling-a-channel) for how disabling works across channels generally.

## Moving off the legacy web chat

The public link channel replaces the legacy web chat, which reached its removal date on 7 December 2026.
The legacy web chat includes the public `/start/` link, email invitations, the chat page those links open, and the full-page chat for logged-in users.
Its entry points keep working until a feature flag switches them off.

!!! note "Who controls the feature flag"
    Open Chat Studio controls the flag on the hosted service.
    Self-hosted operators control it themselves.

Invitations are now read-only: pending sessions are still listed, but you can't create or send new invitations.
The **Share** dialog and the **Invitations** page show the removal date and link to this guide.

### While the flag is off

- Invitation links that were already sent still work.
- An old `/start/` link redirects to the chatbot's public link.
  This happens only if the chatbot has a published version and an enabled public link.

### When the flag is on

- Old `/start/` links, invitation links and email verification links return `410 Gone`, as does the chat page they open.
  The message points participants to the chatbot's public link if it has a live one, and to this guide otherwise.
- A chat that a participant already has open can continue, but reloading the page returns `410 Gone`.
- The full-page chat for logged-in users is deprecated, but the flag doesn't switch it off, so it stays available for now.
  To continue one of your own sessions, use **Continue Chat**, which opens a chat widget instead.

### Move a chatbot to the public link

1. [Publish a version](../../tutorials/versioning_steps.md) of the chatbot if it doesn't have one.
2. [Add a public link](#add-a-public-link) and make sure the channel is enabled.
3. Replace the old `/start/` link, or the invitation emails, with the new public link everywhere you shared it.
4. If you used a `/start/` link, open it to confirm that it redirects to the new public link.
   If the flag is already on, the page shows a message containing the new public link instead.

!!! warning "Some legacy features aren't carried over"
    The public link doesn't support invitations, message rating, or the end-of-chat review.
    Check whether your workflow depends on them before you switch.

### Notifications

Team members who can add channels get an in-app notification about affected chatbots.
A chatbot is affected if both of these are true:

- A legacy web chat session was created for it in the last 30 days.
- It lacks a published version, an enabled public link, or both.

Each affected team gets one notification.
Teams that have the flag on are not notified.

Self-hosted operators: the enforcement flag, the response headers, and the notification task are described in [Legacy web chat retirement](../../tech-hub/legacy_web_chat_retirement.md).

## Troubleshooting

**Participants see a banner instead of the chat**
: Check that the channel's **Enabled** toggle is on and that your chatbot has a published version. Team members can still preview an unpublished chatbot by opening the page while logged in.

**Participants report the chat won't load**
: The page loads the chat widget from `unpkg.com` and its fonts and styles from `cdnjs.cloudflare.com`. If a participant is on a restricted network (for example, a locked-down corporate network), ask them to check that those domains aren't blocked.

**Participants are told to try again later**
: Public link chat starts are rate limited per IP address to prevent abuse. Ask them to wait a moment and try again.

**A returning participant doesn't see their previous conversation**
: This is expected — the conversation lives in that browser tab's session storage, so it ends when the tab closes. It also means a shared or public computer never hands a new participant the previous person's conversation.

## See also

- [Deploy your chatbot to different channels](deploy_to_different_channels.md)
- [Disable a channel](disable_a_channel.md)
