---
title: External Information-System Landscape
description: Taxonomy of systems that may discover, receive, process, compare or use website information.
---

This taxonomy is a research map, not a universal pipeline. A product can span several categories, and its route to information may vary by feature, account, query and date. Verify product-specific statements against dated documentation; unknown acquisition paths remain unknown.

## System categories

### A. Search engines and web indexes

Conventional web search generally involves resource discovery, crawling/fetching, processing, index inclusion, ranking and result presentation. Rendering, snippets and inclusion depend on documented engine behavior and the page. A generative feature integrated with search may use search results or related queries, but does not thereby disclose every processing step.

For example, Google Search Central describes AI Overviews and AI Mode in terms of Google Search index results, possible related searches (query fan-out), grounding and attributed links. This is a Google statement about its Search features, not a model for all Google Gemini experiences or other providers. See the [dated provider access note](/en/03-notes/ai-search-provider-access/).

### B. AI search and answer engines

An AI answer experience may combine a language model with an existing search index, request-time search, supplied documents, a direct URL tool, or authorized connectors. Query rewriting or expansion, candidate selection, ranking, grounding and citation are product-specific. A citation is not a complete trace of the acquisition path.

Examples include Google Search generative features, Gemini API's documented optional Google Search grounding, ChatGPT search and Perplexity. Documentation about a specific API or feature must not be generalized to every product response or query.

### C. Shopping assistants and generative customer journeys

These systems may support product discovery, conversational comparison, recommendation, catalog normalization, merchant feeds, integrations and transaction steps. Their interfaces can draw on structured catalog data rather than public-page DOM.

**Shopping Muse** is used here as a specific category example: the Dynamic Yield developer documentation describes a Shopping Muse API and says recommended-product response attributes are supplied from a product feed. That documentation does not establish how merchants populate the feed, whether public product pages are crawled, or how every deployment works. “Muse” alone is ambiguous; this reference is specifically to [Dynamic Yield Shopping Muse](https://dy.dev/docs/muse), reviewed 2026-12-10.

Google documents Merchant Center product feeds and page-embedded product structured data as distinct ways to share product information, with different roles across its surfaces. OpenAI's Agentic Commerce documentation describes catalog feeds for product discovery and checkout in ChatGPT. These are documented product inputs, not evidence that all shopping assistants use feeds or ignore HTML.

### D. Comparison and aggregation portals

Insurance, financial-product, travel/accommodation, energy, telecommunications and general-product comparison services aggregate information for comparison or discovery. Possible acquisition routes include partner or merchant feeds, APIs, affiliate networks, embedded structured data, direct crawling/scraping, third-party aggregators, and manual or editorial research.

These are possible routes, not claims about any particular portal. Do not assume a portal scrapes every listed provider's public website; establish its data source and update process for the named service and market before drawing conclusions.

### E. Enterprise and vertical information systems

Enterprise search, internal knowledge bases, specialist databases, industry platforms and vertical discovery tools may index private documents or records supplied by an organization's connectors, APIs, imports or data providers. Permission-aware retrieval can operate without public-web discovery. Public website HTML may be irrelevant to a particular response if the system receives a separate authoritative record.

### F. Automated acquisition and extraction tools

Tools can cover distinct functions: crawlers discover and schedule URLs; HTTP clients fetch responses; browser automation can capture a rendered state; parsers construct a tree; main-content extractors select passages; information extractors identify entities, values and relations; normalization maps outputs to a target schema. A single product may combine functions, but the terms are not interchangeable. Record exposed inputs, outputs, configuration and hidden steps.

## Alternative acquisition routes

An external system may obtain website-related information through one or more of these routes:

1. Public-web discovery, crawling and indexing.
2. Direct fetching of a known URL.
3. Browser-rendered page acquisition.
4. Merchant, product or publisher feeds.
5. APIs, partner integrations or affiliate networks.
6. Structured data embedded in HTML.
7. Third-party aggregators or an existing search index.
8. Internal connectors and document stores.

The website's DOM has different influence on each route. An extractor operating on page HTML may be sensitive to delivered or rendered structure. A system consuming a normalized feed may depend more on feed schema and record quality. A search-grounded answer may depend on an index and retrieval stages before a generative model receives page information. A portal using a partner API may depend more on that integration than on public-page markup. These are conditional mechanisms to investigate, not assertions about an unnamed system.

## Conceptual processing model

Use the following as a checklist of observable or hypothesized stages, not as a required order:

`Discovery → Acquisition → Rendering → Parsing → Content extraction → Information/entity extraction → Normalization → Indexing or storage → Segmentation/chunking → Retrieval → Answer, recommendation, comparison, or citation`

Stages may be omitted, reordered, combined, repeated, or hidden. An API feed may bypass page rendering and HTML parsing. Direct URL access may not involve discovery. A query may retrieve from a pre-existing index rather than initiate a new crawl. The website response and an external system's internal processing are different evidence objects; measure only what is observable and name the system, feature and date.

## Source notes

| Source (status; reviewed 2026-12-10)                                                                                                                                                          | Documented claim used here                                                                                                | Limit                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| [Google: Attribution and factuality in Search generative AI features](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) (official provider documentation) | Google describes Search index results, related searches, grounding and linked supporting pages for its Search AI features | Provider statement; not a universal pipeline or independent test                    |
| [Google: Gemini API Search grounding](https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search) (official platform documentation)                    | The Gemini platform documents an optional Google Search grounding tool and grounding metadata                             | API/platform documentation; not every Gemini consumer response                      |
| [Google: Share product data](https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google) (official Search Central documentation)                       | Google documents both product structured data and Merchant Center feeds; it also describes when Google may use each       | Google-specific surfaces; does not describe other shopping systems                  |
| [Google Merchant Center: Structured data markup](https://support.google.com/merchants/answer/6069143) (official product documentation)                                                        | Product markup can support Merchant Center website-crawl feed creation and item updates under stated conditions           | Google product documentation; not a guarantee of discovery or inclusion             |
| [OpenAI: Product feeds](https://developers.openai.com/commerce/specs) (official product documentation)                                                                                        | OpenAI documents structured catalog feeds for discovery and checkout in ChatGPT                                           | Feature and documentation scope can change; not evidence about other ChatGPT routes |
| [Dynamic Yield: Shopping Muse](https://dy.dev/docs/muse) (official developer documentation)                                                                                                   | Developer documentation describes a Shopping Muse API and response product data populated from a product feed             | Does not establish upstream feed acquisition or public crawling                     |

## Research connections

- **Literature and appraisals:** [HTML content processing](/en/02-literature/html-content-processing/), [PAPER-001 — HtmlRAG](/en/03-notes/paper-notes/htmlrag/), and [provider access notes](/en/03-notes/ai-search-provider-access/).
- **Hypotheses and experiments:** [H-001](/en/04-hypotheses/h-001/) and [EXP-001](/en/05-experiments/exp-001/) address bounded local HTML processing; they do not establish external provider behavior. [H-002](/en/04-hypotheses/h-002-semantic-html/) and [EXP-002](/en/05-experiments/exp-002-entity-relationships/) separately concern semantic product–attribute relationships.
- **Evidence and guidance:** Consult the [evidence matrix](/en/06-evidence/matrix/) and the [extractability](/en/07-guidelines/extractability/) and [content architecture](/en/07-guidelines/content-architecture/) guideline areas. No project finding establishes a universal acquisition route or system pipeline.

Related: [AI search & information systems](/en/knowledge/ai-systems/), [acquisition, processing & evaluation](/en/knowledge/processing-and-evaluation/), and [GEO & AI visibility](/en/knowledge/geo-and-ai-visibility/).
