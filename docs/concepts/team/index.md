---
hide:
  - toc
---
# Team Settings

Open Chat Studio (OCS) supports multiple organizations/departments working in the same system while keeping their data completely separate.
Each organization is called a **Team**.
Teams have their own settings, private data, and chatbots.

As an OCS user, you can belong to several teams at once, with a different role in each.
For example, you can be a **Team Admin** on one team and a **Chat Viewer** on another.
Roles are managed with [User Groups](groups.md).

Team Settings is organized into sections:

- **[Integrations](integrations/index.md)** — configure and manage the external services your chatbots use: LLM & embedding, Speech, Messaging, Authentication, and Tracing providers.
- **[Notifications](notifications.md)** — set up Slack channels that receive the team's notifications.
- **[Members](members.md)** — invite people to the team, and manage their roles and access.
- **[Developers](developer.md)** — manage [Custom Actions](../llm_custom_action.md) and OAuth applications for extending and integrating with your chatbots.
- **[Data & migration](data_migration.md)** — export your team's files, migrate the team to another OCS instance, or delete the team.
  Only Team Admins see this section.
- **[Feature Flags](feature_flags.md)** — where Team Admins turn experimental features on or off for the team.

## Integrations

Global settings are managed at the Team level, from the [Integrations](integrations/index.md) page.
It lists every external service provider your team has connected, as rows in a single table you can filter by category:

- LLM & embedding
- Speech
- Messaging
- Authentication
- Tracing
- MCP (only visible on teams with that feature enabled)

A single **Add integration** button connects a new provider in any category.

Every provider's edit page also has a **Usages** tab that shows where your team references that provider.
See [Find Where a Provider Is Used](../../how-to/team/find_provider_usages.md).

## Notifications

The [Notifications](notifications.md) section is where Team Admins set up Slack channels to receive the team's notifications.

## Members

The [Members & access](members.md) section lists everyone with access to your team, active members and pending invitations together in one table.
Team Admins invite people, assign them roles, and remove access from there.

## Developers

The [Developers](developer.md) section groups the tools for extending OCS.
[Custom Actions](../llm_custom_action.md) let a chatbot call an external HTTP service.
Setup steps are in the [Custom Action Tech Hub Guide](../../tech-hub/custom_action/index.md).
OAuth applications let external systems read or write your team's data through the API.

## Data & migration

The [Data & migration](data_migration.md) section lets Team Admins export the team's files, register a migration public key, and delete the team.
This section is only visible to Team Admins.
See [Migrate a Team to Another Instance](../../tech-hub/migrate_team.md) for the full walkthrough of moving a team to a different OCS server.
The move includes its chatbots, configuration, and chat history.

## See also

- [Integrations](integrations/index.md)
- [Notifications](notifications.md) — set up Slack channels for team notifications
- [Members & access](members.md)
- [Developers](developer.md) — Custom Actions and OAuth applications
- [Data & migration](data_migration.md) — export team files and migrate to another instance
- [Feature Flags](feature_flags.md) — experimental features your team can turn on
- [User Groups](groups.md)
