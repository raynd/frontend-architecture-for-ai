---
title: Website & content architecture
description: Connect content, HTML, delivery and quality decisions to research questions and candidate guidance.
---

Website architecture encompasses editorial information, content models, document structure, implementation and delivery—not semantic HTML alone. These decisions affect what a site offers to a client; what an external system retains or uses must be evaluated separately.

For a taxonomy of possible consumers and acquisition routes, see the [external information-system landscape](/en/knowledge/system-landscape/). Website markup has a more direct potential role when the declared path processes page HTML than when it consumes a normalized feed, API record, or existing index.

## Content and document structure

[Semantic HTML & DOM literature](/en/02-literature/semantics-dom/) and the [content architecture guideline area](/en/07-guidelines/content-architecture/) frame questions about headings, relationships, sections and extraction. The [semantic HTML guideline area](/en/07-guidelines/semantics-dom/) contains illustrative candidate patterns, not validated GEO recommendations. The [glossary](/en/13-reference/glossary/) owns terminology and element definitions.

Keep DOM complexity (node counts, nesting, depth and structural patterns) separate from DOM noise, which is content or markup judged irrelevant to a declared extraction task. A content-to-noise ratio is meaningful only for a named representation, task, annotation scheme, common unit and denominator. Navigation, disclaimers, legal terms, repeated components and metadata can be relevant; do not classify them as noise by default. Extraction precision and recall measure different properties against a declared reference and are not synonyms for complexity or content-to-noise.

[Structured data literature](/en/02-literature/structured-data/) and [entity architecture](/en/07-guidelines/entities/) address metadata and entity relationships. Structured data, visible content and extra facts are distinct variables; a consumer's use must be established for that consumer.

The exploratory [multi-representation project](/en/03-notes/research-projects/multi-representation/) connects semantic HTML, content modeling, Markdown, headless CMS and structured data, including an AEM case study; its candidates are not approved guidelines.

## Implementation and delivery

The [rendering and crawling literature area](/en/02-literature/rendering-crawling/) and [EXP-003](/en/05-experiments/exp-002/) examine availability across rendering strategies. SSR, SSG, CSR and hybrid labels alone do not describe the exact initial response, rendered DOM or crawler behavior. Routing, caching, hydration and failure handling also shape what a client can access.

## Cross-cutting quality and evaluation

[Accessibility](/en/07-guidelines/accessibility/) and [performance](/en/07-guidelines/performance/) have independent human-centered and technical rationales. Conformance or faster delivery does not by itself establish retrieval or citation gains. Content quality, provenance, security, multilingual consistency and maintainability also require context-specific assessment.

For the research boundary, see [scope](/en/01-foundation/scope/) and [research questions](/en/01-foundation/questions/); for stage-level measurement, see [acquisition, processing & evaluation](/en/knowledge/processing-and-evaluation/).

The [GEO & AI visibility topic](/en/knowledge/geo-and-ai-visibility/) distinguishes application outcomes and provider-specific audits from directly measured frontend or extraction effects. The reported audit score in EXP-006 has not been verified and is not evidence that DOM noise caused a score.

## Research connections and next topics

- **Document structure:** [PAPER-002](/en/03-notes/paper-notes/simpdom/) and [PAPER-003](/en/03-notes/paper-notes/dom-lm/) provide indirect context for active [H-001](/en/04-hypotheses/h-001/) and [EXP-001](/en/05-experiments/exp-001/), and planned [H-003](/en/04-hypotheses/h-002/). The [evidence matrix](/en/06-evidence/matrix/) records the limits; the [semantic guideline area](/en/07-guidelines/semantics-dom/) contains an unapproved candidate.
- **Delivery and metadata:** proposed [H-004](/en/04-hypotheses/h-003/) / [EXP-003](/en/05-experiments/exp-002/) concern rendering; [H-005](/en/04-hypotheses/h-004/) / [EXP-004](/en/05-experiments/exp-003/) concern structured data. See the [rendering](/en/07-guidelines/rendering/) and [structured data](/en/07-guidelines/structured-data/) guideline areas, not approved recommendations.
- **Content organization:** proposed [H-006](/en/04-hypotheses/h-005/) includes the separately evaluated retrieval claim preserved in [H-007](/en/04-hypotheses/h-006/); [EXP-005](/en/05-experiments/exp-004/) and the [content architecture guideline area](/en/07-guidelines/content-architecture/) connect the questions. The [architecture observations](/en/03-notes/architecture-observations/) are notes, not findings.

Future subject pages could cover information architecture, content modeling, DOM architecture, metadata and provenance, and quality attributes; add them only when supported by substantive material.
