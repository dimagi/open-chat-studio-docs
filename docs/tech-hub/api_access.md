# API access to OCS chatbots

Using the API allows you to interact with your chatbot programmatically.
This is especially useful when you use a third-party system to evaluate your chatbot.
API access is enabled by default for all chatbots.

To get started, you will need an API key, which you can generate by going to your [profile page][profile-page].

For the endpoints and the schema, see the [API documentation][api-docs].
For how requests are authenticated, including OAuth2, see the [API overview](../api/index.md#authentication).

When you send a message through the Chat API, you can include a `context` object.
Your chatbot's prompts can read this data as [remote context](prompt_variables.md#remote-context).

## See also

- [Prompt Variables Reference](prompt_variables.md) — read remote context sent through the Chat API in prompts
- [Getting started with OAuth2](../api/getting_started_with_oauth.md) — authenticate with OAuth2 instead of an API key
- [Migrate a Team to Another Instance](migrate_team.md) — uses an API key to sync a team between servers

[profile-page]: https://openchatstudio.com/users/profile/
[api-docs]: https://openchatstudio.com/api/docs/
