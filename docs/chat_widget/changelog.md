# Changelog

## General upgrade guide

This guide will help you upgrade from previous versions of the Open Chat Studio Widget to the latest version. Please follow these steps carefully to ensure a smooth transition and also review any changes and upgrade steps between your current version and the latest version.

## :octicons-rocket-24: Quick Upgrade Steps {#quick-upgrade-steps}

### 1. Update the script tags

**Update your script tags to use the latest version:**

```bash
<script
  src="https://unpkg.com/open-chat-studio-widget{LATEST_VERSION_NUMBER}/dist/open-chat-studio-widget/open-chat-studio-widget.js"
  type="module"
  async
  ></script>
```

Go to https://www.npmjs.com/package/open-chat-studio-widget to get the latest version number.

### 2. Review Your Implementation
Check your current HTML implementation and compare it with the [latest properties reference](reference.md#properties-reference).

## Changelog

!!! warning "About deprecated versions"

    Versions marked :octicons-alert-16: **Deprecated** are no longer supported after the
    sunset date shown on each entry, and may stop working. Upgrade to a supported version
    to stay current — see the [Quick Upgrade Steps](#quick-upgrade-steps) above.

### v0.16.0 (2026-11-19)

* Add the `show-new-chat-button` attribute for kiosk mode. When set to `"true"`, a "Start new chat" button appears beside the message input once the conversation has messages, so participants can start over without waiting for the session to end. Clicking it opens the same confirmation dialog as the header button in standard mode. The attribute defaults to `false`, so existing kiosk embeds are unchanged.
* Stop a file upload that finishes after the participant starts a new chat from sending the previous message into the new chat.

### v0.15.0 (2026-11-10)

* Tell participants on the team's block list that they are blocked. Previously, the widget showed the generic "Something went wrong." error when a blocked participant sent a message or uploaded a file.

### v0.14.0 (2026-11-05)

* Let participants download files that the chatbot attaches to a message. Each attachment with a download link appears as a button in the message, and clicking it saves the file. If a download fails, the widget shows an error in the chat and the conversation continues. Adds the `attach.download` and `error.download` translation keys. See [Downloading Chatbot Attachments](reference.md#downloading-chatbot-attachments).
* Add a dark theme. Set `theme="dark"` on the widget element to switch the launch button and chat window to dark colours. Embedded widgets default to `"light"`, so existing embeds are unchanged. Any CSS variables you already set on the element still apply on top of the dark defaults. See [Theme](reference.md#theme) and [CSS Styling](styling.md#dark-theme).
* Show a generic send error to participants on the team's block list. Previously, a blocked participant's session was ended and the widget started a new chat; it now shows "Something went wrong." in the chat and keeps the session open. The same applies to file uploads from a blocked participant. The widget never shows the server's reason for the refusal.

### v0.13.0 (2026-09-16)

* Render messages typed by the participant as plain text. Markdown and HTML in a user message now appear exactly as typed instead of being formatted, so the `--code-bg-user-color`, `--code-border-user-color` and `--code-text-user-color` CSS properties no longer have any effect. Bot, system and welcome messages still render markdown as before.
* Keep OAuth credential mode conversations going past the session token's lifetime. The widget now tracks when the session token expires and renews it in the background, asking your `authTokenProvider` for a fresh token, so participants keep chatting on the same session instead of being told the session expired. Renewal only happens when `authTokenProvider` is set, and it doesn't count as participant activity for `persistent-session-expire`. It also needs an Open Chat Studio backend that supports session token renewal — against an older backend the widget falls back to the previous "session expired, start a new chat" behaviour. See [OAuth credential mode](reference.md#oauth-credential-mode).
* Collect a chatbot's consent form in the widget. If the chatbot's published version has a consent form, the welcome message and starter questions behave as usual, and the participant is only asked to consent when they send their first message: the composer is replaced by the consent text and an "I agree" button, and accepting sends the message they already typed. The browser remembers the acceptance against the consent form's version, so a returning participant isn't asked again and republishing the form asks everyone again with the new text. Whether an acceptance survives the visit follows `persistent-session` — see [consent forms](reference.md#consent-forms).

### v0.12.0 (2026-08-27)

* Add an `authTokenProvider` property for chatbots whose Chat Widget & API channel requires an OAuth token. Set it to a function returning a token (or a promise for one); the widget calls it each time a chat session starts and sends the result as a bearer token. `authTokenProvider` is a JavaScript property with no HTML attribute equivalent, and your own backend must mint the tokens, so a copy-paste snippet embed cannot use this mode. See [OAuth credential mode](reference.md#oauth-credential-mode) — note that the channel setting this depends on is not yet configurable in Open Chat Studio.
* Remove `.bmp` and `.svg` from the file picker's image types. These formats aren't accepted by the LLM providers, and the server now rejects them at upload with a clear error message.
* Expose the running widget version on the element. Read the `data-widget-version` attribute (e.g. `element.getAttribute('data-widget-version')`) or call the `getVersion()` method to tell which release is deployed on a page.
* Add `persistent-session="tab"` to scope session persistence to a single browser tab. The conversation survives a reload of that tab (it is kept in `sessionStorage`) but is forgotten when the tab is closed. The existing `true` (browser local storage, still the default) and `false` values are unchanged, and clearing a session now only clears the storage the widget itself is using.
* Show a "Start new chat" button in kiosk mode once the session has ended, so a shared device can be handed to the next person without reloading the page. The button is hidden for read-only widgets and for widgets resuming a specific `session-id`.
* Auto-generated user IDs are now `ocs:<uuid v4>` instead of a timestamp-based string. IDs already stored in a browser keep working.
* Send the browser's timezone when a chat session starts. Open Chat Studio stores it on the participant, so the chatbot can refer to dates and times in the user's local time. Unrecognised timezones are ignored rather than failing the session.

### v0.11.0 (2026-07-23)

* Add a `disabled` option that puts the widget into read-only mode. Chat history stays visible and scrollable, but the message composer and send controls are disabled and sending is blocked, and starter questions are hidden.
* Add a configurable banner. Set `banner-message` to show an always-visible notice, and style it with `banner-style` (`default`/`info`/`warning`/`error`) and `banner-position` (`top`/`bottom`). The banner works on its own or together with `disabled`.

### v0.10.0 (2026-06-26)

* Add a public JavaScript event API. The widget now dispatches lifecycle events (e.g. `ocs:open`, `ocs:message:sent`, `ocs:message:received`, `ocs:session:started`) on the `<open-chat-studio-widget>` element, so you can react to them with `addEventListener`. See the [events reference](reference.md#events) for the full list.

### v0.9.1 (2026-06-11)

* Fix: include CSRF and common headers on file uploads.
* Fix: don't persist the widget's open/closed state in kiosk mode.
* Fix: stop polling and disable the message composer once a session ends.
* Dependency updates.

### v0.9.0 (2026-06-11)

* Support for session tokens — used to authenticate chat sessions, including file uploads, with automatic recovery if a token is rejected.
* Surface API deprecation notices — logs a warning when the chat API is approaching its sunset date and an error once it has passed.

### v0.8.0 (2026-06-05)

* Add a `session-id` parameter to resume an existing chat session. (Used internally within the Open Chat Studio platform.)

### v0.7.0 (2026-05-06)

* Widget now persists its open/closed state across page navigations when `persistent-session` is enabled (the default)
* Display dynamic progress messages in the typing indicator during task processing (e.g., "Searching documents...")
* Change file attachment bar background color to neutral gray for improved visual clarity

### v0.6.0 (2026-01-27)

* **NEW: Page Context Support** - Pass page-specific context to the bot with each message

    * New `pageContext` property to send dynamic context data (e.g., current user role, page location)
    * Must be set using JavaScript as a plain object (not an HTML attribute)
    * Context is automatically included with every message sent by the user
    * Useful for personalizing bot responses based on the current page state

* **Enhanced File Upload Support** - Now accepts all text-based file types

    * Added support for all text file types via `text/*` MIME type
    * Users can now upload any text-based files, not just predefined formats
    * Includes .txt, .csv, and all other text/* types

### v0.5.2 (2025-11-03) { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Update default button logo to use the Open Chat Studio avatar
* Fix welcome messages and starter questions not being displayed when provided in translation files
* Improvements to session handling

### v0.5.1 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Change language codes for Italian and Portuguese to use standard codes: `ita` -> `it`, `por` -> `pt`

### v0.5.0 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Allow users to drag and reposition the chat-widget launch button when it’s fixed, to avoid obscuring page content.
* **NEW: Internationalization Support**
    * Added built-in translations for 9 languages: English, Spanish, French, Arabic, Hindi, Italian, Portuguese, Swahili, and Ukrainian
    * New `language` property to set widget UI language (e.g., `language="es"`)
    * New `translations-url` property to load custom translations from a JSON file
    * All UI strings can now be customized through translations
    * Content properties (`button-text`, `header-text`, `welcome-messages`, `starter-questions`, `typing-indicator-text`) can be overridden in translation files

#### Deprecation Warnings
* The following HTML text attributes are now deprecated and will be removed in a future major release. You should migrate these to use the new translation system:
    * `header-text` -> `branding.headerText` translation key
    * `typing-indicator-text` -> `status.typing` translation key
    * `new-chat-confirmation-message` -> `modal.newChatBody` translation key

#### Upgrade Guide
1. **No immediate action required** - existing implementations continue to work unchanged
2. **To enable internationalization:**
     * Add `language="xx"` attribute for built-in language support
     * Or add `translations-url="https://yoursite.com/translations.json"` for custom translations
3. **To migrate content to translations (recommended):**
     * Create a custom translations JSON file with your content
     * Remove corresponding deprecated HTML attributes and use the translation file instead
     * See the [internationalization documentation](reference.md#internationalization) for details

### v0.4.8 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Fix horizontal scrollbar styling.
* Improve scrolling behavior for new messages.
* Scroll to bottom when loading the window.

### v0.4.7 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Fix regression in font size consistency.

### v0.4.6 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Add support for sending messages with attachments.
    * Enabled by setting `allow-attachments="true"`
    * See the [file attachments](styling.md#file-attachments) section in the style guide for available CSS properties.
* Update the 'Start a new session' icon.
* Add a confirmation dialog when starting a new chat.
    * Customize the text using the `new-chat-confirmation-message` attribute.
    * See the [confirmation dialog](styling.md#confirmation-dialog) section in the style guide for available CSS properties.
* Customize the typing indicator text using the `typing-indicator-text` attribute.
* Update message background and text colors.
    * See the [messages](styling.md#messages) section of the style guide.
* Update link CSS styling.
    * New properties `--message-user-link-color`, `--message-assistant-link-color`, `--message-system-link-color`.
* Removed unnecessary CSS properties for padding (`--*-padding*`).
* Added `--success-text-color` CSS property.
* Error handling improvements.
* Fix full screen mode layout.

### v0.4.5 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Internal API changes

### v0.4.4 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Merge width & height vars:
    * `--button-icon-width`, `--button-icon-height` -> `--button-icon-size`
* Fix launch button styling.
    * Correctly apply font size and borders.
* Add variables to control header font and icon size:
    * `--header-font-size`
    * `--header-button-icon-size`
* Support for placing text in the window header using the `header-text`.
    * Use `--header-text-font-size` and `--header-text-color` to style it independently of the other header elements.

### v0.4.3 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Fix markdown styling
* Allow customizing the chat window width and height using the following CSS vars:
    * `--chat-window-width`
    * `--chat-window-height`
    * `--chat-window-fullscreen-width`
    * See the [styling guide](./styling.md#chat-window) for details.
* Change size units from `rem` to `em`.

### v0.4.2 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Fully configurable styling via CSS properties.

### v0.4.1 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

* Improved styling.
* Replaced 'expand' with 'fullscreen' mode.

#### Attribute changes

##### Added

* `allow-full-screen`: Allow the user to make the chat window full screen.

##### Removed

* `expanded`

### v0.4.0 { .deprecated }

:octicons-alert-16: **Deprecated** — sunset 2026-10-01

!!! warning

    This is a full rebuild of the widget and includes breaking changes. See the [upgrade guide](#upgrading-from-03x) for details.

* Enhanced Mobile Experience
    * Improved responsive design for mobile devices
    * Better touch interactions and scrolling
* Draggable Chat Window
    * Desktop users can now drag the chat window to reposition it
* [Button Customization](reference.md#button-customization)
    * You can now set a button icon and change the button shape
* [Welcome Messages](reference.md#welcome-messages) & [Starter Questions](reference.md#starter-questions)
    * Display welcome messages when the chat opens
    * Provide clickable starter questions to help users get started
    * Both support rich markdown formatting
* [Session persistence](reference.md#persistent-sessions) across page loads
    * Store session data in browser local storage to allow resuming sessions across page loads.

#### Upgrading from 0.3.x

The minimal steps required to upgrade are to replace the `bot-url` attribute with the `chatbot-id` attribute:

``` { .diff .annotate }
  <open-chat-studio-widget
-     bot-url=".../experiments/e/{CHATBOT_ID}/embed/start/"
+     chatbot-id="{CHATBOT_ID}"
  </open-chat-studio-widget>

```

The `chatbot_id` can be extracted from the `bot-url` by copying the UUID from the URL as shown above.

## Upgrade Checklist
✅ Check These Items

**Property Names:** Ensure all property names use kebab-case (e.g., chatbot-id, not chatbotId)
**JSON Properties:** Verify that welcome-messages and starter-questions are properly formatted
**JSON strings:**

```bash
<!-- ✅ Correct -->
welcome-messages='["Message 1", "Message 2"]'

<!-- ❌ Incorrect -->
welcome-messages="Message 1, Message 2"
```

**API Base URL:** If you were using a custom API URL, ensure the api-base-url property is set correctly

**Boolean Properties:** Use string values for boolean properties:

```bash
<!-- ✅ Correct -->
visible="true"
expanded="false"

<!-- ❌ Incorrect -->
visible={true}
expanded={false}
```
