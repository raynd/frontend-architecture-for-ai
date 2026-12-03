---
title: Literature Review
description: Literature map, source register, and review protocol.
---

## Review status

Three targeted, user-nominated source appraisals are available: [PAPER-001 — HtmlRAG](/en/03-notes/paper-notes/htmlrag/) (reviewed 2026-11-04), [PAPER-002 — SimpDOM](/en/03-notes/paper-notes/simpdom/), and [PAPER-003 — DOM-LM](/en/03-notes/paper-notes/dom-lm/) (both reviewed 2026-12-02). This is not a completed systematic search. The two DOM-model papers support a narrow observation about learned, task-specific extraction; they do not establish that frontend architecture changes improve general extraction. No project experiment, project finding, or validated guideline results from these appraisals.

## Synthesis from the selected appraisals

SimpDOM and DOM-LM report that learned models can use DOM-tree context and markup-related signals for particular attribute-extraction, information-extraction, and question-answering tasks under benchmark conditions. Neither compares semantic HTML with generic `div` markup, tests a legacy-versus-modern frontend intervention, or establishes a benefit for search ranking, RAG retrieval, generated answers, AI visibility, or citations. This is indirect context for [H-001](/en/04-hypotheses/h-001/) and [H-002](/en/04-hypotheses/h-002/), not confirmation. [EXP-005](/en/05-experiments/exp-005/) remains a proposed bundled implementation comparison; it cannot isolate the contribution of any one structural signal.

## Literature register

Add one row per verifiable source. Include stable identifiers, publication status, method, findings as reported by the source, limitations, and relevance. Use the linked [paper note template](/en/03-notes/paper-notes/) for detailed appraisal.

| Paper ID                                       | Paper title                                                                             | Authors                                                                  | Year | Venue                                                                          | DOI or URL                                                         | Publication status                                                       | Research topic                                            | Methodology                                                                             | Main findings                                                                                                                     | Limitations                                                                                                                    | Relevance                                                                                |
| ---------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | ---: | ------------------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------------ | --------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| [PAPER-001](/en/03-notes/paper-notes/htmlrag/) | HtmlRAG: HTML is Better Than Plain Text for Modeling Retrieved Knowledge in RAG Systems | Jiejun Tan; Zhicheng Dou; Wen Wang; Mang Wang; Weipeng Chen; Ji-Rong Wen | 2025 | WWW ’25                                                                        | [10.1145/3696410.3714546](https://doi.org/10.1145/3696410.3714546) | Published conference paper; arXiv v2 appraised                           | HTML representation and post-retrieval processing         | Six QA datasets; cleaning, block-tree pruning, representation comparisons and ablations | Authors report favorable QA results and token reduction; individual metrics include counterexamples                               | Static HTML, US-EN retrieval, model/converter/context dependence; no website-ranking or citation experiment                    | Indirect motivation for structure-preservation research; no blanket evidence level       |
| [PAPER-002](/en/03-notes/paper-notes/simpdom/) | Simplified DOM Trees for Transferable Attribute Extraction from the Web                 | Yichao Zhou; Ying Sheng; Nguyen Vo; Nick Edmonds; Sandeep Tata           | 2021 | arXiv preprint v1; related same-author WSDM ’22 publication noted in appraisal | [arXiv:2101.02415v1](https://arxiv.org/abs/2101.02415v1)           | Preprint appraised; later related publication not independently compared | DOM context and markup for attribute extraction           | Few-shot and cross-vertical node classification on SWDE; site-invariant nodes removed   | Authors report higher average F1 than named baselines at most tested seed counts; k=1 and restaurant ablation are counterexamples | Task-specific supervised extraction; benchmark/site-template limits; does not test frontend changes or main-content extraction | Indirect context for H-002 and EXP-005; no semantic-HTML or general extractor conclusion |
| [PAPER-003](/en/03-notes/paper-notes/dom-lm/)  | DOM-LM: Learning Generalizable Representations for HTML Documents                       | Xiang Deng; Prashant Shiralkar; Colin Lockard; Binxuan Huang; Huan Sun   | 2022 | arXiv preprint v1                                                              | [arXiv:2201.10608v1](https://arxiv.org/abs/2201.10608v1)           | Preprint appraised; no separate peer-reviewed venue verified             | Structure-aware representations for webpage understanding | Self-supervised DOM-aware pretraining; attribute extraction, OpenIE, and WebSRC QA      | Authors report improvements on selected tasks and benchmarks, including 94.2 value-level F1 in SWDE few-shot extraction           | Prepared benchmark HTML and task-specific learned models; no frontend intervention, public search ranking, or citation test    | Indirect context for structure-aware extraction; no direct frontend guideline            |

## Thematic areas

- [GEO & AEO](/en/02-literature/geo-aeo/)
- [Semantic HTML & DOM](/en/02-literature/semantics-dom/)
- [Rendering & Crawling](/en/02-literature/rendering-crawling/)
- [Structured Data & Entities](/en/02-literature/structured-data/)
- [RAG & Information Retrieval](/en/02-literature/rag-retrieval/)
- [HTML Content Processing](/en/02-literature/html-content-processing/)
- [HTML vs. Plain Text](/en/02-literature/html-vs-plain-text/)
- [Evaluation](/en/02-literature/evaluation/)

## Source review checklist

- Verify title, author list, year, venue, DOI/URL, and publication status from a reliable source.
- Record search query, database or venue, date searched, and screening rationale.
- Separate the source's claims from this project's interpretation.
- Capture methods and limitations before judging relevance or evidence quality.
- Include null or contradictory results; do not select sources only because they support an expected guideline.
