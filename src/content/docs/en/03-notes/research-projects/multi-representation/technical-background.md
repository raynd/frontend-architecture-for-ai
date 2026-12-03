---
title: Multi-representation technical background
description: Formats, information loss, discovery and the continuing role of HTML and the DOM.
---

**Scope:** conceptual analysis informed by the [annotated sources](/en/03-notes/research-projects/multi-representation/sources/), not observed provider behavior. The [existing processing literature](/en/02-literature/html-content-processing/) and [HTML-versus-text review](/en/02-literature/html-vs-plain-text/) remain canonical background.

## Formats, discovery and consumers

| Representation       | Content and creation                                                                          | Discovery and possible consumers                                              | Losses and limits                                                                                                                             |
| -------------------- | --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| HTML / DOM           | Elements, links, metadata and interactions; server output and/or script-built DOM             | Links, sitemaps, search, direct URL; browsers, crawlers, parsers and agents   | Raw HTML may omit client-rendered content; a DOM snapshot depends on execution, state and timing.                                             |
| Markdown             | Text, headings, lists, links and images; generated from a model or converted from HTML        | Linked URL, explicit API or negotiated response; an accepting agent or parser | Dialects differ; CommonMark has no native table syntax, while GFM adds tables. Conversion can lose complex tables, metadata and interactions. |
| `llms.txt`           | Proposed curated Markdown overview and links, authored or generated                           | Conventional location or advertised link; a client must choose to read it     | Not a standard, crawler permission file, sitemap or evidence of provider adoption.                                                            |
| `llms-full.txt`      | Some publishers provide a larger aggregate; contents and naming vary                          | Explicit URL or link; a client must opt in                                    | Not a universally specified counterpart; size, freshness, duplication and scope vary.                                                         |
| JSON-LD / Schema.org | Typed entities and relationships serialized as JSON-LD, typically generated in HTML or an API | Page parsing or an explicitly configured structured-data consumer             | Vocabulary support varies; cannot substitute for visible content or prove consumer use.                                                       |
| XML sitemap          | URL list and optional metadata, generated from publishable URLs                               | Submitted to or discovered by a crawler                                       | Discovery hint, not content, indexing or ranking guarantee.                                                                                   |
| Structured / CMS API | Typed JSON, GraphQL results or another contract from published models                         | Explicit client integration, endpoint documentation and authorization         | Page composition, context, access restrictions and presentation may be absent.                                                                |
| Feeds, PDF, MCP      | RSS/Atom feeds, documents or tool-provided resources; publisher-specific                      | Feed links, URLs or configured tools/connectors                               | Different scopes and access policies; none implies public AI search ingestion.                                                                |

Actual adoption requires documentation or controlled observation for the named consumer. For example, [Cloudflare's documented opt-in edge conversion](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) accepts `text/markdown`; this demonstrates a service capability, not that any particular search provider requests it. It documents `Vary: Accept` and a default content-use signal when the origin supplies none; evaluate policy and cache behavior before adoption.

## Stage boundaries

Discovery identifies candidates; acquisition fetches a response or accesses an API. Parsing/rendering and extraction obtain usable content; normalization changes its form; representation records what survives. Indexing organizes units; retrieval/ranking selects them; generation and citation may use selected context. Any stage may be absent or opaque. A `.md` URL or `llms.txt` may be an additional discovery path, an input actually used by a particular client, or ignored: only the client and observed request can distinguish these.

## Why HTML and DOM remain important

Google documents HTML fetching and a delayed Chromium rendering queue for eligible Search pages; that is not evidence that other crawlers execute JavaScript. Semantic elements, heading hierarchy, landmarks, lists, table headers, links, language, accessible names, descriptions and image alternatives can convey relationships or support human navigation. ARIA augments semantics when appropriate; it does not repair broken interaction or replace native behavior. SSR/SSG can expose content in the initial response; CSR/hydration requires testing the target client's execution and timing.

CommonMark can preserve textual headings, links and image descriptions, and may include raw HTML; GFM adds simple tables. A conversion can nevertheless lose table header associations, DOM nesting, control roles/states, accessible-name relationships, language changes, metadata, runtime state and interactions. Neither a Markdown file nor its absence alone determines whether a site is “AI-ready”: specify consumers, tasks, access, safety and measured outcomes. Good HTML does not guarantee AI retrieval; a Markdown alternative does not excuse inaccessible or broken HTML.

**Technical hypothesis, not a finding:** cleaner, correctly structured HTML may make a particular extractor more robust, including an HTML-to-Markdown converter. It may also be ignored by that extractor; test matched implementations. HTML and Markdown can be independent projections of a versioned content model, but shared templates, computed values and external data may require a composition layer or selective HTML inspection.

## Illustrative projections

For a published model with `title: "Support"`, `body: "Contact our team."` and `contactUrl: "/contact/"`, one serializer might produce `<h1>Support</h1><p>Contact our team. <a href="/contact/">Contact</a></p>`, while another produces `# Support` followed by `Contact our team. [Contact](/contact/)`. This example demonstrates a possible mapping, not equivalence for all semantics: locale, canonical URL, publication status, accessible controls and page-level composition must be governed separately. The example contains no measured outcome.
