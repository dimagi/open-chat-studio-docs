---
title: Set Up and Manage Document Sources
---
# Set Up and Manage Document Sources

[Document sources](../../concepts/collections/indexed_collections/document_sources.md) fetch and index content from GitHub, Confluence, or Google Docs, so your [indexed collection](../../concepts/collections/indexed_collections/index.md) stays current without manual uploads.
This guide covers adding a source, running [syncs](../../concepts/collections/indexed_collections/document_sources.md#how-syncing-works), and reading the sync status and logs.

## Prerequisites

- An [indexed collection](../../concepts/collections/indexed_collections/index.md).
  You can't add document sources to a [media collection](../../concepts/collections/media_collections.md).
- An [authentication provider](../../concepts/team/integrations/authentication_providers.md) of the type your source needs: Bearer Token for GitHub, Basic Auth for Confluence, OAuth Authorization Code for Google Docs.
- The details of the source content to load, such as a GitHub repository URL or a Confluence space key.

## Set up a document source

1. Open your indexed collection from **Collections** in the sidebar.
2. Click **Add Document Source** and choose the source type, for example **GitHub Repository** or **Confluence**.
3. In **Auth provider**, choose the authentication provider.
   The list shows only providers of the type this source accepts.
4. Fill in the source fields.
   The [reference](../../tech-hub/collections/document_sources.md) describes every field for [GitHub](../../tech-hub/collections/github_document_source.md), [Confluence](../../tech-hub/collections/confluence_document_source.md) and [Google Docs](../../tech-hub/collections/document_sources.md).
5. Turn on **Auto Sync** if OCS should also sync the source once a week.
6. Click **Save**.

A sync starts right away.
The source appears above the **Files** list with a status line, and the files appear as they sync.

For example, a support team can add a GitHub source with the file pattern `*.md` and the path filter `docs/`.
The chatbot then answers from the repository's documentation, and each weekly sync picks up edits.

## Manage a document source

Each source has icon buttons beside its name.

| Button | What it does |
|--------|--------------|
| Circular arrows (**Sync Document Source**) | Starts a sync now. |
| Pencil | Opens the source's fields. Saving starts a sync. |
| List (**View Sync Logs**) | Opens the sync log. |
| Trash | Deletes the source and the files it synced, after you confirm. |

### Read the sync status

The line under the source name shows the state of the latest sync:

- **Not yet synced**: no sync has succeeded yet, including when the first sync failed.
- **Syncing**: a sync is running.
  After the first successful sync, the line also shows the date of the previous sync.
- **Last Sync**: the last sync finished without errors.
- **Last Sync (with errors)**: the last sync failed, or finished but some files failed.
  The red dot is the same for both, so open the sync log to tell them apart.

While a sync runs, the file list shows how many files have synced so far.

### Read the sync log

1. Click **View Sync Logs** to open the log, newest first.
2. Check each entry's badge: **Success**, **Completed with errors**, **Failed**, or **In Progress**.
3. Check the counts for **Added**, **Updated**, **Removed**, and **Failed** files.
4. Click **View Error** on a failed run, or **View failed files** on a run that completed with errors, to read the details.

Select **Show errors only** to hide everything except failed runs.
Runs that completed with errors stay hidden by that filter.

### Retry failed files

Fix the cause shown in the log, then start another sync.
If files still show a failed status in the file list, click **Retry Failed Uploads** at the top of the collection page.

## Common issues

- **The sync failed.**
  Check the message in **View Error**, then see [Troubleshooting](../../tech-hub/collections/document_sources.md#troubleshooting).
- **Files or pages are missing.**
  See the troubleshooting for [GitHub](../../tech-hub/collections/github_document_source.md#files-are-missing-from-the-collection) or [Confluence](../../tech-hub/collections/confluence_document_source.md#pages-are-missing-from-the-collection).

## See also

- [Document Sources reference](../../tech-hub/collections/document_sources.md): sync behavior shared by all sources, and troubleshooting.
- [GitHub](../../tech-hub/collections/github_document_source.md) and [Confluence](../../tech-hub/collections/confluence_document_source.md) references: fields and authentication for each source.
- [Authentication Providers](../../concepts/team/integrations/authentication_providers.md): create the credentials a source needs.
