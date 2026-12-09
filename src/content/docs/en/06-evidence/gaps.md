---
title: Research Gaps
description: Questions not yet answered by the available evidence.
---

This register is a preliminary research agenda, not a systematic review or evidence of effects. Priority reflects project usefulness and dependencies, not scientific certainty. The targeted source appraisals are not a completed systematic literature search.

## Initial gaps to assess

- Whether frontend-only changes have measurable effects across independent extraction and retrieval pipelines.
- How source DOM structure survives or is transformed by real parsing and chunking stages.
- Whether structured data provides incremental value when facts are visible and equivalent.
- How rendering behavior varies by crawler and test date.
- How to separate retrieval success from generated answer quality and citation support.
- How transferable local or controlled results are to opaque production systems.

Reclassify these as confirmed gaps only after documenting the search and screening process. Link each gap to relevant questions and literature review coverage.

## Priorities for investigation

| Priority | Question or methodological need                                                                                                                              | Starting points                                                                                                                                 |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| P0       | Measure access, extraction, retrieval, generation and attribution separately; define artifacts, units, labels, denominators and uncertainty.                 | [Metrics](/en/05-experiments/metrics/), [analysis plan](/en/05-experiments/analysis-plan/)                                                      |
| P0       | Document purpose-specific access, permissions and provider/product boundaries without assuming undisclosed internals.                                        | [Provider access](/en/03-notes/ai-search-provider-access/), [acquisition](/en/03-notes/crawlers-content-acquisition/)                           |
| P0       | Trace source HTML, rendered DOM, parser output, normalized text and chunk boundaries; archive intermediate representations.                                  | [HTML processing](/en/02-literature/html-content-processing/), [EXP-001](/en/05-experiments/exp-001/), [EXP-005](/en/05-experiments/exp-004/)   |
| P0       | Execute the search protocol and appraise direct, indirect and contradictory evidence for each scoped claim.                                                  | [Literature search](/en/01-foundation/literature-search/), [paper notes](/en/03-notes/paper-notes/), [evidence matrix](/en/06-evidence/matrix/) |
| P1       | Clarify query processing, retrieval, ranking, grounding and citations by documented product and date.                                                        | [AI systems](/en/knowledge/ai-systems/), [RAG literature](/en/02-literature/rag-retrieval/)                                                     |
| P1       | Test chunking, indexes and retrieval against declared corpora, queries, relevance judgments and fixed baselines.                                             | [HTML vs. text](/en/02-literature/html-vs-plain-text/), [EXP-005](/en/05-experiments/exp-004/)                                                  |
| P1       | Compare initial responses and rendered DOM across delivery strategies and specified clients, not just SSR/SSG/CSR labels.                                    | [Rendering literature](/en/02-literature/rendering-crawling/), [EXP-003](/en/05-experiments/exp-002/)                                           |
| P1       | Separate content, semantics and DOM factors using equivalent facts and controlled contrasts. EXP-006's bundled comparison cannot isolate individual factors. | [Semantics literature](/en/02-literature/semantics-dom/), [EXP-001](/en/05-experiments/exp-001/), [EXP-006](/en/05-experiments/exp-005/)        |
| P1       | Evaluate answer correctness, claim-level source support and citation outcomes separately; report sampling and judgment reliability.                          | [Evaluation literature](/en/02-literature/evaluation/), [metrics](/en/05-experiments/metrics/)                                                  |
| P1       | Separate structured-data format from additional information and test use by a specified consumer.                                                            | [Structured data literature](/en/02-literature/structured-data/), [EXP-004](/en/05-experiments/exp-003/)                                        |
| P2       | Examine accessibility, performance, security, trust, canonicalization, multilingual variation and maintenance independently of unverified GEO effects.       | [Website architecture](/en/knowledge/website-architecture/), [guideline areas](/en/07-guidelines/)                                              |
| P2       | Develop reference architectures and trade-offs only when scoped evidence and validation support them.                                                        | [Guidelines](/en/07-guidelines/), [evidence matrix](/en/06-evidence/matrix/)                                                                    |

## Candidate questions for review

These are possible refinements, not new canonical research-question IDs:

1. Which initial-response, browser-rendered and extracted artifacts are available under a specified client and access policy?
2. Which content and structure differences survive a named parser and chunker, and how do they affect retrieval under fixed conditions?
3. When facts are equivalent in visible text and structured data, which documented consumer uses each representation?
4. How do source selection, attribution and claim support vary across named products, dates and repeated prompts?
5. Which accessibility, delivery and content decisions have independent standards-based justification, and which hypothesized retrieval benefits still require testing?

## Feasibility and evidence boundaries

The three targeted appraisals and two claim-specific C assessments do not validate frontend interventions. Published model results, provider claims, specifications and project observations require separate appraisal. EXP-001–005 remain proposed, without project results; tools, samples, judgments, uncertainty plans and permissions must be finalized before data collection. EXP-006 has no selected or captured source page and requires permission. Add topic pages or research questions only when substantive material and a reviewed scope justify them.
