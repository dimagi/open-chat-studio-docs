# Team Settings: Integrations

You manage every external service your team connects to in one place: the **Integrations** table in Team Settings.
The services include [LLM models](./llm_providers.md), [speech](./speech_providers.md), [messaging](./messaging_providers.md), [authentication](./authentication_providers.md), and [tracing](langfuse_tracing.md).

## The Integrations table

Each row is one configured integration, regardless of type.
For every row you can see:

- **Name** — the label you gave the integration when you created it.
- **Category** — which of the categories below it belongs to.
- **Provider** — the specific provider or service type, for example OpenAI or Twilio.
- **Verification** — the [credential check](llm_providers.md#credential-verification) result for LLM providers, with when the check ran.
  The value is **Verified**, **Check failed** (links to the provider's page with the error), or **Not checked**.
  Provider types with no credential check show a dash.

Depending on your permissions, each row offers **Edit** and **Delete** actions.
Deleting an integration warns you first, since it also removes the integration from anywhere it's currently being used.

### Filtering by category

Category filter pills above the table narrow it down to one category at a time.
Each pill shows a live count of integrations in that category, including categories with none configured yet.

!!! note "MCP"
    An **MCP** category appears alongside the others once MCP servers are generally available.
    Until then it's only visible on teams with that feature enabled.

## Adding an integration

Click **Add integration** to open a single categorized dropdown.
The dropdown is grouped, and each group expands to the providers available in that category.
For example, the **LLM & embedding** group lists OpenAI, Anthropic, Azure OpenAI, and the rest of the [supported LLM providers](llm_providers.md).
Choosing an option takes you straight to that provider's configuration form.

This table and its single **Add integration** entry point replace the separate per-category pages OCS used to show.
For provider-specific setup steps, supported services, models, and credential verification, see:

- [LLM Service Providers](llm_providers.md)
- [Speech Service Providers](speech_providers.md)
- [Messaging Providers](messaging_providers.md)
- [Authentication Providers](authentication_providers.md)
- [Tracing Providers](langfuse_tracing.md)

## See also

- [Team Settings](../index.md)
- [Find Where a Provider Is Used](../../../how-to/team/find_provider_usages.md)
