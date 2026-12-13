# Collections Reference

Advanced reference for [indexed collections](../../concepts/collections/indexed_collections/index.md) and [media collections](../../concepts/collections/media_collections.md).
For a non-technical overview of collections, see [Collections](../../concepts/collections/index.md).

- **[Local Index Optimization](local-index-optimization.md)**: embedding model selection, chunk size, chunk overlap, and tuning guidance for each document type.
- **[Document Sources Reference](document_sources.md)**: sync behavior shared by all sources, and troubleshooting.
- **[GitHub Document Source Reference](github_document_source.md)**: authentication, fields, and behavior for GitHub sources.
- **[Confluence Document Source Reference](confluence_document_source.md)**: authentication, fields, and behavior for Confluence sources.
- **[Metadata Filters Reference](metadata-filters.md)**: how the LLM node's Metadata Filters setting changes collection search.

## Media collection file types

- **Documents:** .txt, .pdf, .doc, .docx, .rtf, .md, .xls, .xlsx, .xlsm, .csv, .tsv, .ics, .vcf
- **Images:** .jpg, .jpeg, .png, .gif, .bmp, .webp, .svg
- **Video:** .mp4, .mov, .avi
- **Audio:** .mp3, .wav
- **Web and code:** .html, .htm, .css, .js, .xml, .yaml, .yml, .py, .c

## Media file summaries in the prompt

The [`{media}` prompt variable](../../concepts/prompt_variables.md) sets where in the prompt the summaries appear.
For example, this prompt:

```text
You are a friendly assistant. Here are some files that you can attach to your responses when you think the user will benefit from it:
{media}
```

becomes:

```text
You are a friendly assistant. Here are some files that you can attach to your responses when you think the user will benefit from it:
* File (id=22, content_type=image/png): This is an image of a border collie
* File (id=23, content_type=application/pdf): This file contains information about the behaviours of border collies
```
