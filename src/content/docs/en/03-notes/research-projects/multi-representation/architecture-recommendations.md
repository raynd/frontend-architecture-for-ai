---
title: Multi-representation architecture recommendations
description: Standards-based considerations and unapproved architecture candidates.
---

These are **research notes, not approved `FE-###` guidelines**. Follow the [guideline evidence policy](/en/07-guidelines/) before making a general recommendation. Evidence and limits are in [sources](/en/03-notes/research-projects/multi-representation/sources/) and [hypotheses](/en/03-notes/research-projects/multi-representation/hypotheses-and-evidence/).

## Established standards and requirements

Use HTML elements according to their defined meaning, and assess applicable WCAG success criteria for people using the actual interface. For example, identify headings, table headers, links, controls and image alternatives correctly; native semantics and interaction cannot be replaced by a separate Markdown file. Validate with automated checks, keyboard and assistive-technology testing. This is an accessibility and web-semantics rationale, **not** evidence of an AI-search ranking or citation benefit.

## Evidence-supported, narrowly scoped observations

Google documents Search HTML rendering and states `llms.txt` is not required or used as a special Google Search signal. Adobe documents structured fragment delivery and distinct cache layers. PAPER-001 reports context-dependent results for selected RAG representations. These sources justify testing interoperability and freshness in their documented settings; they do not establish that CMS-derived Markdown improves third-party retrieval. No evidence-supported project `FE-###` recommendation has been approved.

## Experimental candidates

**Candidate architecture:** one governed content source, plus explicit page-composition and publication-state inputs, can feed semantic HTML, optional Markdown, JSON-LD and APIs; sitemaps and an optional curated `llms.txt` serve different discovery purposes. Some outputs may instead derive from HTML where this better captures the published page. A single CMS is not necessarily the source of every dynamic or external fact.

- Use Markdown only for a named, verified consumer and measure whether it is selected and useful. Maintain source revision, language, canonical-page mapping and freshness; validate links and do not publish drafts or private content.
- Preserve correct, accessible HTML regardless of an alternative. Test source HTML, rendered DOM and actual interaction separately. An HTML-to-Markdown converter cannot recover content not present in the chosen snapshot.
- Treat JSON-LD as an explicit structured representation, not a substitute for accurate visible content; validate schema and entity references against the approved data.
- For AEM, prototype a model-first pipeline only where published models plus page composition are complete; use hybrid checks or HTML extraction where needed. Test events, reconciliation, invalidation and TTL as described in the [case study](/en/03-notes/research-projects/multi-representation/aem-implementation/).

**Scope and exceptions:** private, personalized, frequently changing, interactive or legally constrained material may be inappropriate for a public Markdown artifact. Simpler sites may not justify the maintenance burden. Neither clean HTML alone nor Markdown alone guarantees “AI readiness”; define consumers and outcomes. Compare the variants in the [draft protocol](/en/03-notes/research-projects/multi-representation/experiment-design/) before claiming extraction, retrieval or citation improvements.
