# Static Router Configuration

Use a [Static Router](../../concepts/pipelines/router_nodes.md#static-router-node) when the path depends on something you already know, such as a participant's preferred language.
It reads a stored value and follows the path whose output keyword matches, without using an AI model.
This guide shows you how to choose the data source, key and output keywords.

## Supported Data Sources

The router can inspect data from three places.
You choose one with the **Data Source** setting:

* [Participant Data](../../concepts/conversations/participant_data.md) - Lasts across sessions (for example, language)
* [Session State](../../concepts/pipelines/state.md#session-state) - Lasts for one session
* [Temporary State](../../concepts/pipelines/state.md#temporary-state) - Lasts for one pipeline run

See [Pipeline State](../../concepts/pipelines/state.md) for when to use each.

## Configuration: Keys and Paths
To configure the router, select **Advanced** on the router node.

### 1. The Key (The "What")
The key is the field name in the data source you want the router to check.
The key must be from one of the supported data sources: Participant Data, Session State, or Temporary State.

OCS supports selecting nested fields via dotted path notation, for example `your_field.your_subfield`.

For example, given the following participant data in JSON format:

```json
{
    "user": {
        "name": "John",
        "language": "EN"
    }
}
```

- key `user.name` resolves to the value of `"John"`
- key `user.language` resolves to `"EN"` as the value

### 2. Configure route output keywords (Where to go)
For each downstream path from this router, set an **output keyword**.

At runtime:

- OCS resolves the configured key to a value.
- OCS compares that value to **output keywords** on downstream paths.
- If a keyword matches, OCS follows that path.
- If no keyword matches, OCS follows the Default Output (marked with a star).

Example:

- Configured key: user.language
- Path A output keyword: EN
- Path B output keyword: FR
- Resolved value: EN

Result: the router follows Path A

#### Keyword Case Behavior
OCS handles keywords as follows:

- Automatic Uppercase: All keywords are stored in uppercase.
  While matching is case-insensitive (for example, `Help` matches `HELP`), we recommend using uppercase during configuration for clarity.

### 3. Matching behavior and fallback
- If the key is missing, routing falls back to Default Output.
- If the key resolves but no output keyword matches, routing falls back to Default Output.
- If part of a nested path is missing (for example, user.profile.language when profile does not exist), routing falls back to Default Output.

## See also

- [Static Router Node](../../concepts/pipelines/router_nodes.md#static-router-node)
- [Configuration for Router Nodes](index.md)
- [Tag a Router's Route](tag_router_routes.md)
- [Pipeline State](../../concepts/pipelines/state.md)
