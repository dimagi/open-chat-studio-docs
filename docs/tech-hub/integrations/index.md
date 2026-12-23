# Integrations

This section covers the two ways a chatbot can call an external service: Custom Actions and the HTTP client in a Python node.
Both use [Authentication Providers](../../concepts/team/integrations/authentication_providers.md) to supply credentials.

## Choose an approach

| | Custom Action | HTTP client in a Python node |
|---|---|---|
| Who calls the service | The LLM, as a tool | Your code, at a fixed point in the pipeline |
| Needs an OpenAPI schema | Yes | No |
| Health monitoring | Yes | No |
| Reuse across chatbots | Configure once, select in each chatbot | Copy the code into each pipeline |

For when to prefer one over the other, see [When to use a Custom Action](../custom_action/index.md#when-to-use-a-custom-action).

## Custom Actions

- **[Custom Actions](../custom_action/index.md)** — Configure an external service from its OpenAPI schema.
- **[Custom Action Health Monitoring](../custom_action/health_custom_action.md)** — Check whether the external service is reachable.
- **[Custom Action Testing](../custom_action/test_custom_action.md)** — Confirm the chatbot calls the service and gets the expected response.
- **[Custom Action Tracing](../custom_action/tracing.md)** — Inspect Custom Action calls in traces.

## Calling external APIs from code

- **[Calling External APIs](../external-api-calls/index.md)** — Example workflow that calls an API from a Python node.
- **[HTTP Client](../external-api-calls/http_client.md)** — Methods, response structure, security features and exceptions.

## See also

- [Custom Action](../../concepts/llm_custom_action.md) — non-technical overview of Custom Actions
- [OCS API Access](../api_access.md) — call OCS itself from another system
