---
title: Crawlers & Content Acquisition
description: Research note separating discovery, search indexing, model training, live retrieval, and connected sources.
---

## Note status

**2026-11-04 — documentation-based conceptual note.** This is not a crawler experiment or a verified account of private provider implementations. See the [provider comparison](/en/03-notes/ai-search-provider-access/) for dated, product-specific sources.

## 2026-12-03 — System architecture and routes into AI answers

**Provenance:** This extension appraises an AI-generated architecture proposal pasted by the researcher on 2026-12-03. No share URL was supplied for this transcript. It is an idea source, not evidence about provider internals. Official sources linked below and in the provider comparison were consulted separately; conceptual diagrams remain project models, not verified vendor implementations.

### Three lifecycles, not one universal pipeline

Separate acquisition and preparation, request-time retrieval, and answer generation. Training is a separate route: information learned in model parameters is not a searchable copy of a website, and a new website update does not automatically update those parameters.

```text
Acquisition / preparation (conceptual alternatives):
Links or sitemaps -> discovery -> permitted HTTP fetch -> response HTML
  -> parsing [and optional browser rendering] -> content representation
  -> optional cleaning / deduplication / segmentation -> searchable store

Request / response (conceptual alternatives):
Prompt -> model without external tools -> answer
Prompt -> optional search / query reformulation -> candidate sources
  -> optional fresh fetch / filtering / reranking -> selected context
  -> generation -> answer with possible source links
Prompt -> authorized connector / API / user-supplied document -> context
  -> generation -> answer with possible source links

Training (separate lifecycle):
Permitted collection -> dataset selection / training -> model parameters
```

Stages may be skipped, repeated, combined, or ordered differently. Retrieval can use an existing index or cache without fetching the current page; a direct URL fetch need not involve search. Citations may be produced during generation or by surrounding software; their presence does not establish an independent validation step. No diagram implies that every prompt searches the web.

### Retrieval is not synonymous with a vector database

| Mechanism                      | Conceptual role                                                     | What must not be inferred                                                 |
| ------------------------------ | ------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Lexical retrieval              | Match terms, often using an inverted index and ranking such as BM25 | Not necessarily a vector search                                           |
| Dense retrieval                | Compare learned representations, often embeddings                   | Does not require a separate commercial vector database                    |
| Hybrid retrieval               | Combine lexical and representation-based signals                    | No universal fusion or ranking formula                                    |
| Entity / graph retrieval       | Resolve entities or traverse explicit relationships                 | Schema.org on a page does not prove a provider builds a graph from it     |
| Retrieval-augmented generation | Supply retrieved external information to generation                 | Does not prescribe a storage engine, web crawler, or universal chunk size |

As foundational reading, [Lewis et al., _Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks_ (NeurIPS 2020)](https://arxiv.org/abs/2005.11401v4) combines a pretrained generator with a dense Wikipedia index. Only the abstract and bibliographic record were checked for this note; this is not a full paper appraisal or evidence for frontend effects or the internals of current assistants.

### Other ways to make content available

“Available to an application” and “visible in public AI search answers” are different outcomes.

| Route or technology                                         | Function and boundary                                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Public pages, crawlable links, XML sitemaps                 | Discovery and access inputs; not promises of indexing or citation                                                                                                                                                                                                                  |
| Search APIs                                                 | Can return ranked sources, snippets, or text to an application; not proof of a consumer assistant's suppliers                                                                                                                                                                      |
| Direct URL tools                                            | Can retrieve a specified resource when enabled; access restrictions and supported formats still apply                                                                                                                                                                              |
| Uploads and permissioned connectors                         | Supply documents under application/account permissions; do not make those documents public search results                                                                                                                                                                          |
| APIs exposed through tools, including MCP                   | The [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) standardizes connecting applications to data and tools. A client must support and configure the integration; publishing an MCP server does not automatically list a website in AI answers |
| Structured data and alternate text/Markdown representations | Can expose explicit fields or another document representation; support and actual consumption must be verified per consumer. They do not replace accessible page content                                                                                                           |
| llms.txt                                                    | A proposal for an overview and links, discussed below; not a crawler-permission standard or demonstrated visibility intervention                                                                                                                                                   |

Do not treat robots.txt, canonical URLs, sitemaps, and structured data as interchangeable controls: they address crawling preferences, canonicalization, discovery, and representation respectively. None substitutes for authorization.

### Consequences for this research

The transcript's proposed framework is useful as a question map, not a new project name, approved standard, or replacement for the existing research lifecycle.

- **Availability:** [EXP-003](/en/05-experiments/exp-002/) can compare initial and rendered content under declared clients. [Google documents JavaScript rendering](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics); this does not establish rendering support for other providers. Initial HTML availability is a candidate resilience measure, not a guaranteed citation benefit.
- **Extraction and relationships:** [EXP-001](/en/05-experiments/exp-001/) compares six paired local legacy/modern page examples as a composite architecture contrast; it does not isolate semantic markup or another individual feature. [EXP-006](/en/05-experiments/exp-005/) remains a separate, planned single-page reconstruction case study. DOM structure, accessibility, and measured extraction are distinct outcomes. “More semantic elements” is not a correctness score.
- **Structured facts and segmentation:** Use [EXP-004](/en/05-experiments/exp-003/) for structured data and [EXP-005](/en/05-experiments/exp-004/) for source structure and downstream retrieval. DOM sections need not become a provider's chunks; embeddings do not imply that wording has a single optimal form.
- **Content/noise:** The transcript's relevant-content/total-extracted-content ratio coincides with EXP-006's primary content density when units, matching, and relevance definitions agree. It is not independent evidence or a provider ranking metric. Supporting, hidden, legal, or interface content is not automatically noise.
- **Public visibility:** A future provider comparison needs explicit product, enabled tools, query set, observation window, indexing conditions, permissions, and source-support annotation. A citation alone does not reveal the acquisition path, and absence of a citation does not prove a failed crawl.

No experiment is added, executed, or expanded by this note. The proposed three-arm comparison confounds semantics, depth, and rendering; the current composite design in EXP-001 does not isolate those factors, and EXP-003 separately studies rendering. The transcript's content-rewriting examples also change wording and facts, so they are not content-equivalent experimental fixtures. No GEO/AEO guideline is approved.

## Discovery, crawling, indexing, and ranking

In this project's terminology, **web scraping** is the broader automated collection and processing of website information, not a synonym for crawling or extracting text. A scraper may fetch a known URL directly, discover URLs through sitemaps or followed links, or use browser rendering and JavaScript automation; not every scraper uses each method. Content extraction selects material, while information extraction identifies facts and relationships. Search engines and AI agents can combine these activities with indexing, retrieval and reasoning in other arrangements. See the [glossary](/en/13-reference/glossary/#web-scraping).

Discovery identifies candidate resources, for example through links or XML sitemaps. Crawling fetches resources. Rendering processes a page, potentially executing JavaScript. Indexing analyzes and organizes content for later retrieval. Ranking orders candidates for a query. None of these stages guarantees completion of the next.

[Google's Search documentation](https://developers.google.com/search/docs/fundamentals/how-search-works) describes its own crawling, indexing, and serving stages and JavaScript rendering. It is not evidence that every AI crawler implements Google's rendering behavior. Likewise, a successful HTTP response does not demonstrate that the important content was extracted, indexed, or cited.

## Five acquisition purposes

| Purpose                          | Typical observation or documentation                    | Inference boundary                                                  |
| -------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------- |
| Search-index crawling            | A documented search crawler fetches URLs for search     | A visit is not proof of index inclusion or rank                     |
| Model-training collection        | A provider documents possible training use              | Not proof of inclusion in a particular training run or live answer  |
| Live search/retrieval            | A product searches while handling an inquiry            | May search existing indexes; “live” is not necessarily a new crawl  |
| Direct user-triggered access     | A fetcher accesses a requested page                     | Not automatically background crawling or training                   |
| APIs, uploads, connected sources | Content is supplied or retrieved through an integration | Public web crawlability may be irrelevant; permissions still matter |

“AI crawler” is an imprecise umbrella term. Record the agent and its documented purpose rather than inferring purpose from the vendor name.

## Search indexes and external APIs

A system may receive URLs, snippets, or extracted text from a search API instead of independently discovering every page. An API request, a page download, and passage retrieval are separate events. The content supplied by an API may differ from both current HTML and rendered DOM.

OpenAI documents that ChatGPT search sometimes uses other search providers; Perplexity documents an API returning ranked results. These disclosures do not reveal all index composition, ranking, parser, or routing details. API availability alone does not establish that a provider's consumer assistant uses the same API internally.

## Connected sources and access policies

Connected services can supply private documents or messages under account and workspace permissions. [OpenAI's connected-app documentation](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt) provides a concrete example. Do not equate access through an authorized integration with anonymous web crawling, or generalize its policies to every provider.

[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) specifies robots.txt crawler rules; it is not authentication. Product controls and user-triggered access require checking the relevant provider policy. XML sitemaps describe candidate URLs using the [Sitemap protocol](https://www.sitemaps.org/protocol.html), not an inclusion guarantee.

## llms.txt: documented proposal, not a proven intervention

The [llms.txt proposal](https://llmstxt.org/) describes a Markdown overview with context and links to LLM-friendly material. This is the proposal author's stated purpose, not independent evidence of retrieval or citation improvement. It is not a replacement for robots.txt or proof that any named provider consumes a site's file.

Actual use, supported scope, discovery mechanism, and downstream effects need provider-specific documentation or an explicit experiment. No llms.txt, crawler rule, or sitemap configuration is introduced by this note.

## Questions to retain

- Which client actually fetched the resource, and can its identity be verified beyond a spoofable user-agent string?
- Was content obtained from an index, a fresh fetch, a cache, an API, or a connector?
- Which representation and timestamp reached the downstream system?
- Which purpose-specific policy applied, and what remains unknown?
- Did extraction, retrieval, or citation occur, rather than merely an HTTP visit?

For future observations linked to [EXP-003](/en/05-experiments/exp-002/), record product/function, date, URL, response, agent verification, rendering conditions, permissions, and the exact observed outcome. This does not alter that experiment's proposed status.

## Further reading

[Provider access comparison](/en/03-notes/ai-search-provider-access/), [rendering and crawling literature](/en/02-literature/rendering-crawling/), [HTML processing](/en/02-literature/html-content-processing/), and the [acquisition glossary](/en/13-reference/glossary/#content-acquisition).
