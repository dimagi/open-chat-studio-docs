# Legacy Web Chat Retirement

Operator reference for the retirement of the legacy web chat.
The legacy web chat covers the public `/start/` link, email invitations, the chat page those links open, and the full-page chat for logged-in users.
The removal date was 7 December 2026 (00:00 UTC).
The date alone doesn't close any route, so the legacy entry points keep working until you turn on the enforcement flag.
For what changes for chatbot builders and how to move a chatbot to the public link, see [Moving off the legacy web chat](../how-to/channels/deploy_public_link_channel.md#moving-off-the-legacy-web-chat).

## Enforcement flag

The `flag_sunset_legacy_web_chat_enforce` flag closes the legacy entry points for the teams it is active for.
See [When the flag is on](../how-to/channels/deploy_public_link_channel.md#when-the-flag-is-on) for what returns `410 Gone` and what stays open.

Set the flag in `/admin/flags/`, per team or for everyone.
The flag is created on first check, so it may not be listed right away.
It appears after someone opens a legacy entry point or the notification task finds an affected chatbot.
Turning it off reopens the entry points without a deploy.

## Response headers

Every legacy chat route answers with the [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594) deprecation headers, whether or not the flag is on:

| Header | Value |
|---|---|
| `Deprecation` | `true` |
| `Sunset` | `Mon, 07 Dec 2026 00:00:00 GMT` |
| `Link` | `<https://docs.openchatstudio.com/how-to/channels/deploy_public_link_channel/>; rel="successor-version"` |

The removal date is the `LEGACY_WEB_CHAT_SUNSET_AT` constant in the application code, not an environment variable.

## Notification task

The Celery beat task `ocs_notifications.tasks.notify_http_sunsets` runs daily at 02:30, so Celery beat must be running for the notices to go out.
See [Notifications](../how-to/channels/deploy_public_link_channel.md#notifications) for which chatbots count as affected, who is notified, and when.

## See also

- [Moving off the legacy web chat](../how-to/channels/deploy_public_link_channel.md#moving-off-the-legacy-web-chat) — what changes for chatbot builders and how to move a chatbot to the public link
- [Operator changelog](https://github.com/dimagi/open-chat-studio/blob/main/CHANGELOG.md) — upgrade notes that introduced the flag and the task
