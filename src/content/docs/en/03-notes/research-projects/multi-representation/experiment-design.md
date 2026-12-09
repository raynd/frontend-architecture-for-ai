---
title: Multi-representation experiment design
description: Draft controlled comparison of CMS-derived and HTML-derived representations.
---

**Draft; not preregistered or run.** No dataset, tool, access permission, execution environment or canonical `EXP-###` has been assigned. Align any future formal protocol with [EXP-001](/en/05-experiments/exp-001/), [EXP-005](/en/05-experiments/exp-004/) and the [analysis plan](/en/05-experiments/analysis-plan/); do not change their scope.

## Variants and identifiable contrasts

| Variant     | Browser HTML                                    | Markdown  | Source                   |
| ----------- | ----------------------------------------------- | --------- | ------------------------ |
| A           | Same semantic HTML as B/C                       | None      | CMS-derived page         |
| B           | Same semantic HTML as A/C                       | Available | Structured content model |
| C           | Same semantic HTML as A/B                       | Available | Extracted rendered HTML  |
| D, optional | Matched facts, intentionally less semantic HTML | Available | Structured content model |

All variants share authored facts, wording, locale, entities, publication state and HTML output except D. Keep A/B/C HTML byte-identical where possible. Record any intentionally lost semantics rather than claiming perfect equivalence.

**Two separate estimands:** (1) compare B's model-derived Markdown with C's HTML-derived Markdown under a forced-input, fixed consumer to estimate generation-source effects; (2) compare A versus B/C under a predeclared _discovery/selection policy_ to estimate availability plus selection effects. The latter is not a pure format effect: if the consumer never chooses Markdown, A and B may be equivalent. Compare equal information and equal token budgets as separate analyses; these answer different questions. Do not index both copies without controlling duplicate-candidate effects. D is exploratory and confounds markup with any changed interaction; a factorial, matched HTML contrast is needed to assess compensation.

## Dataset and ground truth

Before execution, obtain permission for public or synthetic fixtures; no client content is assumed available. Pilot a diverse, versioned corpus of editorial pages, product/entity pages, nested lists, simple and complex tables, images with alt text, multilingual content and pages with composed or dynamic content. Include negative/unanswerable questions and overlapping entity names. Freeze page-level facts, links, section hierarchy, entity IDs/attributes/relations, canonical URL, locale and permitted publication state in a manifest. Define exact inclusion rules for shared navigation and legal text.

Create gold labels independently of the outputs under test, with two blinded annotators and adjudication; report disagreements and agreement. Split by page/entity family, not chunks, to prevent leakage. Pilot first, then predeclare sample size, smallest meaningful effect and power/precision based on pilot variance; do not treat pilot outcomes as confirmation.

## Procedure

1. Freeze fixtures, page revisions, converters, extraction settings, crawler/client capabilities, dataset licenses, queries and gold labels. Verify content parity independently; record deviations and state-specific exclusions.
2. Generate B from model and C from one frozen rendered DOM with a named viewport, consent state, JavaScript/network policy and wait condition. Archive response HTML, DOM, Markdown, content type, hashes, timestamps and conversion logs.
3. Run named extractors over each selected input; evaluate facts, structure and entities before retrieval. Freeze chunking, embedding or lexical retriever, query set, relevance judgments, index settings and k; retain intermediate chunks and source/section mappings.
4. Evaluate retrieval on a fixed corpus and blinded queries; randomize variant order and repeat stochastic stages with declared seeds. For answer quality, use the same generator, prompt, context budget and citation policy; retain prompts, outputs and citations.
5. Test freshness by controlled publication, update and unpublication with monitored cache layers; document failures and retries. Analyze paired differences by page/query with clustered bootstrap confidence intervals, missing runs and prespecified subgroup/multiple-comparison policy. Report nulls and counterexamples.

## Metrics and limitations

| Outcome    | Operational definition and caveat                                                                                                                                                                                                                                                                          |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Facts      | Precision = correct extracted facts / all extracted facts; recall = correct gold facts recovered / gold facts; F1 is their harmonic mean. Report counts and define zero-denominator cases before running.                                                                                                  |
| Structure  | Recall and precision of annotated heading→section, list-item order, table cell→header, metadata and link-target associations; exact-match and partial matches require a frozen rubric. Some Markdown dialects cannot encode every relation.                                                                |
| Entities   | Entity/attribute/relation precision and recall using canonical IDs and normalized values; report disambiguation errors and ambiguous matches separately. An entity mention is not a correct relationship.                                                                                                  |
| Retrieval  | Recall@k = relevant gold units represented in top k / all relevant units; Precision@k = relevant returned units / k; MRR = mean reciprocal rank of first relevant result, zero when absent. Define mapping from chunks to gold sections and duplicates, and report unanswerable-query behavior separately. |
| Answers    | Blinded claim-level factual support and completeness, citation precision = supported cited claims / cited claims, and unsupported-claim rate = unsupported claims / all claims. Define claims, abstentions, multiple citations and denominators; citation presence alone is not support.                   |
| Operations | Bytes and tokenizer/version-specific tokens, generation wall time, publication-to-visible latency, stale/error rate, cache hit/miss and measured maintenance person-hours. Define clock start/end and observation windows.                                                                                 |

Select one primary extraction outcome and one primary retrieval outcome before confirmatory execution. No result from a particular parser, model, local index or retrieval pipeline establishes behavior of commercial providers; deployment studies require separate permissions, monitoring and designs.
