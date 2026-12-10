---
title: Research Introduction
description: Scope, motivation and evidence approach for research on website architecture and external information systems.
---

## Why study website architecture in an automated information ecosystem?

Websites are used by people and browsers, but their information may also be encountered by conventional search engines, AI search and answer products, generative assistants, shopping and product-discovery systems, comparison portals, enterprise and vertical search, crawlers, scrapers, browser agents, and retrieval-augmented generation (RAG) or knowledge-base applications.

These are categories, not one shared technology. A system may crawl the public web, use an existing index, fetch a user-provided URL, render a page in a browser, receive a product feed or API response, obtain records from a third-party aggregator, or search a permissioned connector. Some systems combine routes; others do not touch the public website at answer time.

Where a system consumes a website response, frontend and content architecture may affect which information is available and how a particular parser or extractor can recover its structure and relationships. A system supplied through a normalized feed, API, or existing index may depend on different representations and processing choices. The influence of a website therefore depends on the system, acquisition path, task, and observable stage; it is not assumed to be universal.

## The research problem

Successful HTTP access is not equivalent to usable information. A page may not be discovered or selected; the relevant response may be incomplete, inaccessible, or dependent on rendering. A processing pipeline may include navigation and repeated boilerplate, discard section hierarchy, separate a product attribute from its entity, flatten relationships during conversion, or split related material across chunks. Retrieval can then return incomplete or irrelevant context, and a generated answer may be incorrect or unsupported.

These are possible failure points to measure, not claims that every system follows the same sequence. Research must distinguish the website's observable response from external processing that may be undocumented.

## Scope

The project investigates how website and frontend decisions relate to:

- HTML semantics; DOM hierarchy, nesting, grouping and complexity.
- Task-defined DOM noise and content-to-noise relationships.
- Rendering strategy and content available in initial and rendered responses.
- Web crawling, scraping, acquisition and content extraction.
- Information extraction, entities and entity–attribute relationships.
- Structured data, JSON-LD, product data feeds and alternate representations.
- Content normalization, document structure, segmentation and RAG chunking.
- Retrieval, controlled comprehension, answer quality and source attribution.
- GEO, AEO and AI visibility as application domains and possible outcomes—not as a single standardized technical method.

Accessibility, performance, maintainability, security and conventional SEO are relevant adjacent concerns where a question or design calls for them. They are not automatic outcomes of every experiment.

The [research questions](/en/01-foundation/questions/) and [scope and limitations](/en/01-foundation/scope/) define the current programme. [Knowledge](/en/knowledge/) maps the system landscape and technical concepts; canonical questions, protocols, evidence and guidance remain in their corresponding lifecycle sections.

## What this research does not assume

- Machine-readable HTML is not proof of machine understanding.
- Crawlability or a successful fetch does not prove indexing; indexing does not prove retrieval.
- Retrieved content does not guarantee a correct answer.
- A citation does not by itself prove that the linked page supports every answer claim.
- A GEO audit score is a result under that audit's provider, method, version and observation conditions—not a universal measure of visibility.
- Results from a controlled local parser or RAG pipeline do not establish commercial-provider behavior.
- A difference between composite implementations does not identify a causal effect of one HTML feature.
- A vendor's marketing description or public interface does not disclose its full acquisition, ranking, or generation pipeline.

The goal is appropriately qualified, technology-independent architecture guidance grounded in traceable evidence—not a universal GEO checklist or a guarantee of inclusion, recommendation, or citation in any platform.

## Research approach and evidence types

The programme uses controlled HTML fixtures and matched page variants to compare declared interventions while checking content parity. It proposes reproducible acquisition and extraction, human-reviewed ground truth, explicit entity and relationship scoring, and separate stage-specific measures. Controlled local retrieval and comprehension may be evaluated when appropriate. External systems are assessed separately and only when their behavior and observations can be directly specified.

Real-world material is a separately qualified observational context. It can illustrate applicability or generate questions, but a case study with co-varying implementation features does not isolate a single cause. No experiment described in the workspace should be treated as executed until its record reports data collection and results.

Keep evidence types distinct:

| Evidence type                | What it can contribute                                                                    | Boundary                                                                                       |
| ---------------------------- | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Direct experimental evidence | Effects or contrasts measured under a declared intervention, system, outcome and protocol | Applies to the tested units and conditions; hidden downstream stages remain unobserved         |
| Indirect literature evidence | Established results from related studies, standards or specified systems                  | Transfer to a different frontend intervention or provider requires argument and may be limited |
| Observational evidence       | A documented case, audit, log or live-system output under stated conditions               | Does not by itself identify cause or generalize across systems                                 |
| Unverified assumption        | A plausible mechanism or claim without adequate supporting measurement                    | Remains a question, not a finding or recommendation                                            |

The [methodology](/en/01-foundation/methodology/) describes source appraisal, reproducibility and inference. Follow the [Knowledge map](/en/knowledge/) for subject orientation, then the [hypotheses](/en/04-hypotheses/), [experiments](/en/05-experiments/) and [evidence](/en/06-evidence/) for canonical research records.
