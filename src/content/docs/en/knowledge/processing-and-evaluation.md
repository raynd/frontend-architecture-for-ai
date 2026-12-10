---
title: Acquisition, processing & evaluation
description: Follow possible information transformations and evaluate each stage separately.
---

Content may reach an information system through discovery and crawling, a user-triggered fetch, an API or an authorized source. These are different routes with different policies; not every system crawls, renders JavaScript or stores the same artifacts. See [crawler and content acquisition](/en/03-notes/crawlers-content-acquisition/) and the dated [provider comparison](/en/03-notes/ai-search-provider-access/).

The [system landscape](/en/knowledge/system-landscape/) also maps product feeds, partner APIs, aggregators and internal connectors. Where the input is a feed or an existing index, public-page DOM may have little or no direct role in the observed processing path.

## Possible transformations

As a conceptual checklist, consider `discovery → acquisition → rendering → parsing → content extraction → information/entity extraction → normalization → indexing or storage → segmentation/chunking → retrieval → answer, recommendation, comparison or citation`. This is not a universal sequence: stages may be omitted, reordered, combined or hidden.

For a web response, distinguish source HTML from a browser-rendered DOM, a parser's output, extracted or normalized text, and any chunks or index records. A system may remove task-irrelevant material, preserve selected structure or flatten it. [HTML content processing](/en/02-literature/html-content-processing/) discusses these stages; [HTML vs. plain text](/en/02-literature/html-vs-plain-text/) discusses representation. The [paper appraisals](/en/03-notes/paper-notes/) document the settings and limitations of the available studies.

This is a conceptual map, not a claim that a particular provider uses the same parser, chunker, index or retrieved page snapshot. A website controls some inputs and delivery decisions, not the external representation.

The [multi-representation experiment draft](/en/03-notes/research-projects/multi-representation/experiment-design/) proposes separate tests for generation source and format availability; it has not been run.

## Measure outcomes at their own stage

| Stage                  | Example question                                              | Boundary                                                                                                                     |
| ---------------------- | ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Access                 | Was the intended response available to the specified client?  | Availability is not indexing.                                                                                                |
| Extraction             | Did a named pipeline preserve target facts and context?       | Precision, recall and task relevance need explicit references and denominators; extracted text is not necessarily retrieved. |
| Retrieval              | Were judged-relevant units returned for a declared query set? | A local index does not represent every provider.                                                                             |
| Answer and attribution | Are answer claims accurate and supported by cited sources?    | Citation frequency alone does not measure support or causation.                                                              |

Use the shared [metrics](/en/05-experiments/metrics/) and [analysis plan](/en/05-experiments/analysis-plan/) to define artifacts, denominators, comparisons and uncertainty before a run. [EXP-005](/en/05-experiments/exp-004/) proposes a controlled local processing/retrieval comparison; [EXP-006](/en/05-experiments/exp-005/) proposes a bundled case study and cannot isolate individual architecture factors. Neither has been run.

## Research connections and next topics

[PAPER-001](/en/03-notes/paper-notes/htmlrag/), [PAPER-002](/en/03-notes/paper-notes/simpdom/) and [PAPER-003](/en/03-notes/paper-notes/dom-lm/) appraise different representations and tasks. Proposed [H-006](/en/04-hypotheses/h-005/) includes the retrieval claim preserved in [H-007](/en/04-hypotheses/h-006/); EXP-005 evaluates preservation and retrieval separately. The [evidence matrix](/en/06-evidence/matrix/) and [findings](/en/06-evidence/key-findings/) distinguish indirect evidence from project results. The [extractability](/en/07-guidelines/extractability/) and [validation](/en/07-guidelines/validation/) areas are starting points for future guidance, not proof of an effect.

Potential future pages include acquisition and parsing, extraction and normalization, representation and chunking, and retrieval and answer evaluation. Create them when the existing literature and observations can support a distinct synthesis.
