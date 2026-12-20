# Require Two-Factor Authentication for a Team

Team Admins can require every member of a team to set up two-factor authentication.
OCS also calls this MFA (multi-factor authentication).
The interface uses both names for the same feature, and this page uses "two-factor authentication" except where it quotes the interface.
Use it when the team handles sensitive data, or when your organization's policy requires it.

## Before you begin

- You must be a Team Admin.
- You need an authenticator app, because the requirement applies to you too.
- Every member without two-factor authentication is redirected to set it up on their next page load, so tell your team before you turn it on.

## Turn on the requirement

1. Open **Team Settings** and select **Members** (users icon) in the menu on the left.
2. In the **Members & access** section, find the **Two-factor authentication** card and select the **Require two-factor authentication** checkbox.
3. Select **Save**.
4. On your next page load, you're redirected to the **Setup Two-Factor Authentication** screen, because the requirement applies to you too.
   Scan the QR code with an authenticator app, or enter the secret shown on the screen.
5. Enter the token the app generates and select **Activate**.

Only Team Admins see the card.

## Expected outcome

After you select **Save**, the message **MFA requirement enabled.** appears.
On your next page load, you're redirected to set up two-factor authentication.

## What members see

On their next page load, every member who hasn't set up two-factor authentication is redirected to the setup page with the message "Two-factor authentication is required for this account. Please set it up to continue."
Members whose email address isn't verified are sent to their email settings first, because two-factor authentication can only be set up once the address is verified.
Once a member has set it up, they can use OCS as before.

The requirement follows the person across all their teams: if a member of your team also belongs to another team, they must set up two-factor authentication there too, even if that team doesn't require it.

API keys, OAuth tokens, and webhooks aren't affected, so integrations keep working while members set up two-factor authentication.

## Turn off the requirement

In **Team Settings → Members**, clear the **Require two-factor authentication** checkbox in the **Two-factor authentication** card and select **Save**.
The message **MFA requirement disabled.** appears.

## See also

- [Team Settings: Members](../../concepts/team/members.md)
- [User Groups](../../concepts/team/groups.md)
