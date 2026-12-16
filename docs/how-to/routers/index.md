# Configuration for Router Nodes

The [Default Output](#the-default-output) and [route tags](#route-tagging-observability) work the same way on LLM Routers and Static Routers.
To learn how each node type works and when to use it, see [Router Nodes in Pipelines](../../concepts/pipelines/router_nodes.md).

For router-specific how-to guides, see:

- [LLM Router Configuration](llm_router.md)
- [Static Router Configuration](static_router.md)

## Settings for both router types

To find a router's settings, select **Advanced** on the router node.

### The Default Output

Every router has one Default Output, so the conversation continues when nothing else matches.
It is marked with a filled star in the node configuration.
To change it, select the star next to a different output keyword.

In this example, `GENERAL` is the Default Output:

```mermaid
flowchart LR
    m([Message]) --> r{LLM or Static Router}
    r -.HIV.-> hiv[HIV node]
    r -.TB.-> tb[TB node]
    r -."GENERAL ★ or no match".-> gen[General node]
```

The router uses the Default Output when:

- **LLM Router:** the model returns no valid route, or no classification at all.
- **Static Router:** the key is missing, or its value matches no output keyword.

### Connecting outputs

A router output doesn't have to be connected to a node.
Use this when one path needs no further processing, such as a safety check that only acts on unsafe messages.
The [Safety check in parallel](../chatbots/workflow_cookbook.md#safety-check-in-parallel) pipeline recipe shows a router with an unconnected output, running alongside the node that writes the reply.

You can also connect several outputs to the same node, or one output to several nodes.
See the [multiple outputs examples](../../concepts/pipelines/parallel.md#multiple-outputs).

<a id="route-tagging-observability"></a>

### Route Tagging

Route tags record which path the router chose for each message.
They are different from the tags you add to other nodes:

- **Router nodes:** turn on the **Tag Output Message** toggle.
  OCS builds the tag name as `<node_name>:<route_name>`, so it tells you which route was chosen.
- **[Other nodes](../chatbots/tag_node_output.md):** enter your own text in the **Message Tag** field.
  The tag tells you which node produced the message.

To turn on route tags, see [Tag a Router's Route](tag_router_routes.md).

### Tracing

OCS records a [trace](../../concepts/tracing.md) for every conversation turn, with no setup.
Use it to debug a turn where the chatbot took an unexpected path.
To see the detail of an LLM Router's model call, use [Langfuse Tracing](../../concepts/team/integrations/langfuse_tracing.md).

## See also

- [Router Nodes in Pipelines](../../concepts/pipelines/router_nodes.md)
- [Workflow Cookbook](../chatbots/workflow_cookbook.md)
- [Parallel Pipelines](../../concepts/pipelines/parallel.md)
- [Tags](../../concepts/conversations/tags.md)
