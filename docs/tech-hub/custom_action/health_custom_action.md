# Custom Action Health Monitoring

Open Chat Studio (OCS) regularly checks whether Custom Actions that have a [health check path](index.md#team-settings-fields) are available, so you can see whether the connection is working.

## How Custom Action health checks work

OCS automatically checks each Custom Action that has a [health check path](index.md#team-settings-fields) and is used by a chatbot that isn't archived.
Custom Actions that no active chatbot uses are not checked automatically.

If a check finds that a previously working Custom Action has gone down, a [notification](../../concepts/notifications.md) is sent to team members who can manage Custom Actions.

## Viewing health status

You can view the health status of your Custom Actions in two places in the [Developers](../../concepts/team/developer.md) section of **Team Settings**:

1. **Custom Actions table**: The list of Custom Actions gives you a quick view of which services are available, along with a [status indicator](#health-status-values).
2. **Custom Action page**: When you open a Custom Action for your team, you can check and refresh its status while updating the configuration.

## Manual health checks

In addition to automatic monitoring, you can manually trigger a health check at any time.
This is useful when:

- you have just configured a new Custom Action and want to verify connectivity immediately
- you have made changes to your external service and want to confirm that it is still reachable
- the automatic check shows that a service is down and you want to verify that it is back online

When you run a manual check, the result appears right away.
A check also runs when you create a Custom Action.
Manual checks and checks on creation run for any Custom Action with a health check path, including unused ones.
They record the resulting status.
The team is notified only when the status changes to Down for a Custom Action that a chatbot can call.

## Health status values

A Custom Action can report one of the following states:

- **Up**: the external service is reachable and responds successfully to the health check
- **Down**: the external service could not be reached or returned an error
- **-**: no health check has completed, so the status is unknown. This can occur when:
    - the Custom Action has no health check path
    - the Custom Action is not configured correctly, so the check cannot run
    - the Custom Action was recently created and has not been checked yet

For a Custom Action that no chatbot uses, the status shown comes from the last check that ran.
That result may be out of date.
Run a manual check to refresh it.

!!! tip "Troubleshooting"
    If a Custom Action shows as **Down** or is not behaving as expected, verify that:

    - the base URL is correct and accessible
    - your Authentication Provider credentials are valid
    - the OpenAPI schema matches the deployed API
    - the external service is running and accepting connections
    - any firewall or network rules allow connections from OCS

## See also

- [Notifications](../../concepts/notifications.md) — how health check failures and other issues are surfaced to your team
- [Failure notifications](./index.md#failure-notifications) — alerts for Custom Action calls that fail during a conversation
