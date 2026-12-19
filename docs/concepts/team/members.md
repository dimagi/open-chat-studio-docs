# Team Settings: Members

The **Members & access** section of Team Settings lets Team Admins [invite people](#inviting-a-new-member), review who has access, and [control what each person can do](#editing-a-members-role).
Active members and pending invitations appear together in one table, so you can see everyone who can reach your team at once.

## The members table

Each row is either an active member or a pending invitation:

- **Member** — avatar, display name, and email address.
- **Roles** — badges showing every [User Group](groups.md) the person belongs to.
- **Status** — **Active**, with details of when they last logged in (or "Never logged in"), or **Invited**, with the date the invitation was sent.
- **Actions** — role and [removal](#removing-a-member-or-invitation) controls, described below.

### Searching and filtering

You can search by name or email.
You can also filter by **Role** to see everyone with a particular [User Group](groups.md).
Filter by **Status** to show only **Active** members or only **Invited** people.

## Requiring two-factor authentication

Team Admins can require every member of the team to set up two-factor authentication (also called MFA, for multi-factor authentication, in the OCS interface), so a stolen password alone doesn't give access to the team's data.
The requirement applies to the person, not just the team: someone in several teams needs two-factor authentication for all of them if any one requires it.
The setting is off by default.

See [Require Two-Factor Authentication for a Team](../../how-to/team/require_two_factor_authentication.md) to turn it on and for what members see.

## Inviting a new member

Team Admins add people to the team by invitation, using **Invite people**.
Each invitation is an emailed link to join the team, sent when the Team Admin selects **Send Invitation**.

An invitation counts as a pending member.
The invited person appears in the [members table](#the-members-table) straight away with **Invited** status, and stays there until they accept.

A pending invitation can be managed in two ways:

- **Resend** sends the invitation email again, for example if the original was missed.
- **Cancel** withdraws the invitation, so the link no longer gives access to the team.

## Editing a member's role

Select the edit (pencil) icon on a member's row to open their details.
The details page shows their information, alongside a form for changing their roles.

You can't edit your own role from this page — only another Team Admin can change it.
See [User Groups](groups.md) for what each role grants access to.

## Removing a member or invitation

Select the remove (X) icon on a member or invitation row, then confirm.
You can also [open a member's details](#editing-a-members-role) and select **Remove from Team** (or **Leave Team** for your own membership).
Removing a member revokes their access immediately; they must be invited again to regain it.

!!! note
    A team must always keep at least one Team Admin.
    If you try to remove the last one, OCS blocks the action until another member is made a Team Admin.

## See also

- [Team Settings](index.md)
- [User Groups](groups.md)
- [Require Two-Factor Authentication for a Team](../../how-to/team/require_two_factor_authentication.md)
- [Integrations](integrations/index.md)
- [Developers](developer.md)
