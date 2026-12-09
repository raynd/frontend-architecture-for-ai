---
title: Multi-representation content architecture
description: Proposed research into CMS-derived and HTML-derived representations for machine consumers.
---

**Status: exploratory research and protocol draft, 2026-12-03. No experiment has been run and no guideline approved.** The seven `MR-H1`–`MR-H7` labels are local questions in this note, not new canonical `H-###` records. Formal hypotheses and experiments require separate Markdoc records and review.

## Research questions

1. Does a representation generated from a structured content model preserve facts and relationships, and support retrieval, better than an equivalent representation extracted from rendered HTML in a specified pipeline?
2. What roles remain for semantic HTML and the DOM when some consumers can access Markdown or other representations?

The answer is not known in general. Providers and products may discover, fetch, render, normalize and retrieve different inputs. Markdown availability does not establish consumption, and a citation does not disclose the source representation.

## Scope and method

Compare HTML, Markdown, curated `llms.txt`, structured data, sitemaps and APIs; investigate acquisition and provider documentation; use AEM as a Cloud Service as a case study. Accessibility, SEO, AEO, GEO and AI visibility overlap but have different objectives. Review dated primary documentation and the existing [PAPER-001 appraisal](/en/03-notes/paper-notes/htmlrag/); then design controlled, content-equivalent tests with independently annotated ground truth. This is a targeted source review, not a systematic review.

## Project documents

- [Technical background](/en/03-notes/research-projects/multi-representation/technical-background/)
- [Provider content access](/en/03-notes/research-projects/multi-representation/ai-provider-content-access/)
- [AEM as a Cloud Service case study](/en/03-notes/research-projects/multi-representation/aem-implementation/)
- [Experiment design](/en/03-notes/research-projects/multi-representation/experiment-design/)
- [Hypotheses and evidence](/en/03-notes/research-projects/multi-representation/hypotheses-and-evidence/)
- [Provisional architecture recommendations](/en/03-notes/research-projects/multi-representation/architecture-recommendations/)
- [Annotated sources](/en/03-notes/research-projects/multi-representation/sources/)

## Related research

Start with the three Knowledge maps: [AI systems](/en/knowledge/ai-systems/), [website architecture](/en/knowledge/website-architecture/) and [processing and evaluation](/en/knowledge/processing-and-evaluation/). Existing [H-001](/en/04-hypotheses/h-001/), deferred [H-003](/en/04-hypotheses/h-002/) and [H-006](/en/04-hypotheses/h-005/) address related questions; [H-007](/en/04-hypotheses/h-006/)'s retrieval claim is consolidated into H-006. Proposed [EXP-001](/en/05-experiments/exp-001/) and [EXP-005](/en/05-experiments/exp-004/) use distinct comparisons; [EXP-004](/en/05-experiments/exp-003/) concerns JSON-LD.
