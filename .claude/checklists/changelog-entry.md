# Changelog Entry Checklist

Check only the entry added in this PR.

## Format

- [ ] One line, under 700 characters (markdownlint fails at 750).
- [ ] Main (`docs/changelog.md`): under a date heading such as "Oct 9, 2026" (no leading zero), newest first, with one prefix: `**NEW**`, `**CHANGE**`, `**BUG**`, `**MIGRATION**`.
- [ ] Widget (`docs/chat_widget/changelog.md`): a bullet with no prefix under a version heading such as `v0.13.0 (2026-09-16)`.

## Prefix and content

- [ ] Main only: the prefix matches the wording. `NEW` adds a capability, `CHANGE` alters existing behaviour, `BUG` fixes behaviour that did not work as intended, `MIGRATION` tells the reader what to do. A mismatch is a verb that belongs to another prefix ("added" under `BUG`, "fixed" under `NEW`) or a `MIGRATION` entry with no action.
- [ ] A breaking or position-dependent change (renamed, removed, reordered) says what the reader must do.
- [ ] Gated changes name the gate: feature flag, team, or self-hosted only.

## Accuracy and links

- [ ] Bold UI labels, backticked identifiers and flag names match the docs changes in this PR, or the existing pages in `docs/` (Grep them) when the PR changes none.
- [ ] Links point to an existing file and heading.
- [ ] A `**NEW**` entry for a UI feature links to a docs page or the PR changes one (a suggestion, not a required change).

## Style

- [ ] No internal details (PR numbers, module names) and no mannered prose (see `AGENTS.md`).
