# Authentication Providers

Authentication Providers are used to authenticate with external services via HTTP API calls.
They are setup in your [Team](../index.md) settings so you can manage your authentication credentials for integrations.

These credentials are used by features like [Custom Actions](../../llm_custom_action.md), the [HTTP Client](../../../tech-hub/external-api-calls/http_client.md) in Python nodes, and [Document Sources](../../collections/indexed_collections/document_sources.md).
GitHub document sources need a Bearer Token provider, Confluence document sources need a Basic Auth provider, and Google Docs document sources need an OAuth Authorization Code provider.

## User-Agent header

By default, requests made with an Authentication Provider send the User-Agent header `OpenChatStudio (+<site URL>)`, where `<site URL>` is the address of the Open Chat Studio instance.
This lets the external service identify requests from Open Chat Studio.

The default is replaced when:

- a self-hosted instance sets the `OUTBOUND_USER_AGENT` setting
- a Custom Action's OpenAPI spec declares a `User-Agent` header parameter
- an API Key provider uses `User-Agent` as its header name, in which case the key is sent as the User-Agent

## Authentication Provider Types

Select the type that matches the API service you will be using.

### Basic Auth

Basic Auth is a simple authentication scheme built into the HTTP protocol where you provide the username and password.

### API Key

API Key is a simple authentication scheme that involves sending a key with the request to authenticate the user.
The key is sent in a header of the request.
The name of the header can be customized when creating your Authentication Provider.
The header name must be a valid HTTP header name: letters, digits and the characters `` !#$%&'*+-.^_`|~ ``, with no spaces, colons or other separators.
`Host` and `Transfer-Encoding` can't be used.
Typing a space in the **Header Name** field enters a hyphen, so `X Api Key` becomes `X-Api-Key`. Pasted text is not changed.

A provider saved with an invalid header name before this check was added fails each request with an error that names the problem. Edit the provider and correct the header name to fix it.

### Bearer Token

Bearer Token is a type of access token that is sent with the request to authenticate the user.
The token is sent in the Authorization header of the request.

### OAuth Authorization Code

OAuth Authorization Code lets OCS access a service on your behalf after you grant permission on the service's sign-in page.
OCS refreshes the access token when it expires.
[Google Docs document sources](../../../tech-hub/collections/document_sources.md#google-docs) use this type.

### CommCare

[CommCare HQ](https://www.commcarehq.org/) uses a custom authentication scheme as described in the [CommCare Documentation][1]

[1]: https://dimagi.atlassian.net/wiki/spaces/commcarepublic/pages/2279637003/CommCare+API+Overview#API-Key-authentication
