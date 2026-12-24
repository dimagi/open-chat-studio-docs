---
title: Metadata Filters Reference
---
# Metadata Filters Reference

This page describes how the **Metadata Filters** setting of the LLM node changes collection search.
For setup steps, see [Filter Collection Search by Metadata](../../how-to/collections/filter_collection_search_by_metadata.md).

## Settings

The **Metadata Filters** setting appears on the [LLM node](../../concepts/pipelines/nodes.md#llm-node) after you select an indexed collection.
Each filter has a key and a value, for example `district` = `Khayelitsha`.

These rules apply to metadata filters:

- **Keys**: A key must not be blank or duplicated. OCS rejects the node otherwise.
- **Matching**: A row must match every filter to be returned.
- **Case**: Keys and values must match exactly, including case.
- **Remote indexes**: The setting has no effect on remote indexes.

## How filtered search works

When at least one filter is set, the search differs from an unfiltered search:

- **Full-text matching only.**
  OCS does not embed the query, so the filtered search does not match by meaning.
- **Any query word matches.**
  A row matches if it contains at least one word of the query.
  An unfiltered search does not work this way.
- **Words split on punctuation.**
  OCS splits the query into words at punctuation.
- **Queries without searchable words.**
  If the query is empty or has only punctuation or stopwords, the search returns the first matching rows.
  The rows come back in the order they were indexed.
- **Reranking still runs.**
  If the collection has a reranker provider and rerank model configured, OCS reranks the filtered results.
  See [How local indexes retrieve content](../../concepts/collections/indexed_collections/local_and_remote_indexes.md#how-local-indexes-retrieve-content).

## When no row matches

The search tool tells the model which filters it applied.
The model can report that no matching content exists for those filters.

## See also

- [Indexed Collections](../../concepts/collections/indexed_collections/index.md)
- [Local Index Optimization](local-index-optimization.md)
