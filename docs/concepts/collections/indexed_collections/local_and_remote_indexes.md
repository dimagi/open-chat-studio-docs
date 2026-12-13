---
title: Local and Remote Indexes
---
# Local and Remote Indexes

An [indexed collection](./index.md) stores its files in an index that the chatbot searches.
In OCS, there are two types of indexes:

- [Remote Index](#remote-index)
- [Local Index](#local-index)

## Which should I use?

| | Remote Index | Local Index |
|---|---|---|
| **Managed by** | Your [LLM provider](../../team/integrations/llm_providers.md) (e.g. OpenAI) | OCS |
| **Setup** | Simpler — the provider handles everything | More steps — you choose the embedding model |
| **Embedding model** | Selected by the provider | You choose |
| **Chunking** | Done by the provider, using the chunk size and overlap you set in OCS | Done by OCS, using the chunk size and overlap you set |
| **Collections per LLM node** | Max 2 (OpenAI limit) | Unlimited |
| **Best for** | Getting started quickly | More control, or more than 2 collections |

!!! tip "Start with a Remote Index"
    If you are new to indexed collections, start with a **Remote Index**.
    Switch to a Local Index if you need more than 2 collections or want to [choose a specific embedding model](../../../tech-hub/collections/local-index-optimization.md#choosing-an-embedding-model) for your content type.

## Remote Index
Remote indexes are hosted and managed by your LLM provider, which indexes your uploaded files and chooses the embedding model.

### Supported LLM providers
- OpenAI

!!! warning "OpenAI limit of 2 remote index collections"

    When using remote (OpenAI-hosted) indexed collections, you can select a **maximum of 2 collections** when configuring a LLM node.

    The limit comes from OpenAI's API, although it's not specifically documented.
    Local indexes are not affected.

### Supported file types
Remote indexes accept the same file types as [local indexes](#indexing-options).

### Checking why a file failed to index

If a file fails to index, its entry in the collection's file list shows a red status badge.
Hover over the badge to see why it failed — for example, a rejected API key, an exceeded quota, or a dropped connection.
This message comes directly from your LLM provider.

!!! note "Provider error messages are shown as-is"
    OCS doesn't filter or mask the provider's error message.
    Some providers redact sensitive details automatically, but not every provider does.
    OpenAI, for example, masks your API key in its own error message.

## Local Index

Local indexes are hosted and managed by OCS.
When you create one, you choose the embedding model.
See [Local Index Optimization](../../../tech-hub/collections/local-index-optimization.md#choosing-an-embedding-model) for guidance.

### Indexing Options

- **Supported LLM providers**: OpenAI, Voyage AI, Google Gemini
- **Supported file types**: txt, md, pdf, doc, docx, pptx, html and json.
  Common code files also work: c, cs, cpp, java, php, py, rb, tex, css, js, sh and ts.
- **Supported embedding models**: The embedding models available for the LLM provider you select.

`.csv` and `.tsv` files are not accepted through regular file upload.
Add them through [Importing CSV/TSV rows](#importing-csvtsv-rows) instead.

### Chunking and Optimization

OCS breaks uploaded documents into smaller parts called **chunks**.
The default settings work well for most use cases.
For chunk size, chunk overlap and embedding model selection, see [Local Index Optimization](../../../tech-hub/collections/local-index-optimization.md).

### How local indexes retrieve content

Local indexes use the following retrieval features:

- **Hybrid search**: runs for every local index.
  OCS searches by meaning (vector search) and by keywords, then combines the two sets of results.
  By default, content is a keyword match only if it contains every word of the search.
  If no content is a keyword match, the results come from the search by meaning alone.
  A search with [Metadata Filters](../../../tech-hub/collections/metadata-filters.md) uses keywords only.
  Remote indexes use vector search only.
- **Reranking**: runs when the collection has a reranker provider and a rerank model configured.
  A reranker rescores the candidate chunks against the query and returns the best matches.
  Without both settings, OCS keeps the hybrid search ranking.
  If the reranker fails, OCS also keeps that ranking.
- **Contextual retrieval**: runs at indexing time when the collection has it enabled and has a contextualizer provider and model set.
  A chat model writes a short header that places each chunk in its source document.
  OCS embeds the header together with the chunk text.
  If the header can't be generated, the file still indexes without it.
  Imported CSV/TSV rows get no header.

### Importing CSV/TSV rows

You can import a `.csv` or `.tsv` file so each row becomes its own searchable record.
Use **Add Files → Import CSV/TSV rows** on a local-index collection.
This is the only way to add a CSV or TSV file to an indexed collection, because regular file upload doesn't accept them.

Each row is indexed as one chunk.
The chunk text is the file name followed by one `column: value` line for every column in the row.
The columns you tick are also stored as metadata on the row's chunk.
When a chatbot searches the collection, each matching row comes back with its row number and its metadata.

Row import works for local indexes only.
Remote (OpenAI) indexes don't offer the **Import CSV/TSV rows** option.

See [Import CSV/TSV Rows into a Collection](../../../how-to/collections/import_csv_tsv_rows.md) for step-by-step instructions.

## See also

- [Indexed Collections](./index.md): how indexed collections work.
- [Local Index Optimization](../../../tech-hub/collections/local-index-optimization.md): embedding models, chunking, and row import limits.
- [Document Sources](./document_sources.md): sync files from GitHub or Confluence.
