# Team Settings: Data & Migration

In the **Data & migration** section of Team Settings, Team Admins [export the team's files](#downloading-team-files), prepare a [migration](#migrating-to-another-instance), and [delete the team](#deleting-a-team).

## Downloading team files

Use this feature to back up the team's files into a single zip archive.
You can also use it before moving them to another OCS instance as part of a migration.
See [Download Team Files](../../how-to/team/download_team_files.md) for how to start an export and what it contains.

## Migrating to another instance

Team Admins can migrate a team's chatbots, configuration, and chat history to another OCS instance — for example, moving to a self-hosted server.

The **Migration public key** and **Migration mode** controls in this section are part of that process.
See [Migrate a Team to Another OCS Instance](../../tech-hub/migrate_team.md) for the full procedure.

## Deleting a team

Team Admins can delete a team.
The team is disabled immediately and permanently deleted after a 30-day grace period.
Permanent deletion removes everything that belongs to the team, including traces, evaluation messages, and event actions.
OCS also tries to delete the team's remote OpenAI vector stores and uploaded files, but some may remain if that request fails.

To prevent accidental deletion, OCS asks the Team Admin to confirm the deletion.
The Team Admin also chooses who is notified: themselves, the team admins, or all team members.
Those people receive an email when the deletion is scheduled and another when it completes.

### While deletion is pending

- **Pages:** Team members see a "scheduled for deletion" page.
  People outside the team see the team as nonexistent.
- **Chatbots:** Chatbots stop responding on every channel and send no reply, even if the channel has a "disabled" message configured.
- **API:** API requests for the team, including exports, are refused.
- **Background work:** Scheduled and automated work for the team is paused.
- **Invitations and connected apps:** Invitation links to the team stop working, and external apps cannot be authorized to access the team.

### Cancel a deletion

A Team Admin, or a superuser with access to the team, can cancel the deletion during the grace period.
To cancel, use the "scheduled for deletion" page.
OCS restores the team as it was before deletion was scheduled.

!!! warning
    After the grace period ends, deletion cannot be undone.
    To keep a copy of the team's files, [download them](#downloading-team-files) before deleting the team.
    Exports are not available while deletion is pending.

!!! note "Self-hosted operators"
    Self-hosted instances can change the length of the grace period.

## See also

- [Team Settings](index.md)
- [Download Team Files](../../how-to/team/download_team_files.md)
- [Migrate a Team to Another OCS Instance](../../tech-hub/migrate_team.md)
