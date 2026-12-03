---
title: Multi-representation hypotheses and evidence
description: Local, unvalidated hypotheses with support, counterevidence, unknowns and falsification conditions.
---

These are **project-local exploratory hypotheses**, not canonical `H-###` records or established findings. Evidence labels below describe source type, not a project A–D evidence rating. “No direct counterevidence identified” is not proof of absence. See the [experiment design](/en/03-notes/research-projects/multi-representation/experiment-design/) and [sources](/en/03-notes/research-projects/multi-representation/sources/).

## MR-H1 — Model-derived Markdown reduces extraction errors

- **Support:** A structured model can explicitly encode fields and references (Adobe documentation); this is a capability, not a measured advantage.
- **Counterevidence:** HTML-derived output can include composition absent from a model; [PAPER-001](/en/03-notes/paper-notes/htmlrag/) illustrates value of retained HTML structure, but does not compare these generation routes.
- **Unknown:** mapping completeness and actual extractor error rates.
- **Test / falsify:** compare B versus C against independently annotated facts with the same consumer. A prespecified confidence interval excluding a meaningful B advantage, or showing higher B error, would contradict the scoped advantage; a null alone is not equivalence.

## MR-H2 — Markdown can improve retrieval in some pipelines, not universally

- **Support:** Markdown exposes textual headings and links (CommonMark); possible retrieval benefit is a technical hypothesis.
- **Counterevidence:** PAPER-001 reports context-dependent QA comparisons including HTML and Markdown conversions, not universal Markdown superiority.
- **Unknown:** retriever, tokenizer, chunking, corpus and budget interactions.
- **Test / falsify:** compare fixed-pipeline retrieval on matched Markdown and HTML inputs; a reproducible advantage in one declared setting supports the existential part. Consistent absence across specified representative settings weakens it but cannot disprove the claim for every possible pipeline.

## MR-H3 — Structured models preserve more entity relationships

- **Support:** typed fragment models and JSON-LD can explicitly encode relationships; this does not ensure they are complete or correctly generated.
- **Counterevidence:** published HTML can contain relationships missing from fragments; HTML-aware models in [PAPER-002](/en/03-notes/paper-notes/simpdom/) and [PAPER-003](/en/03-notes/paper-notes/dom-lm/) use structural context on specific tasks, not a CMS comparison.
- **Unknown:** the gold entity graph and per-field coverage.
- **Test / falsify:** compare B and C entity/attribute/relation precision and recall using blinded IDs and gold relationships. A declared meaningful advantage for C or an equivalence interval excluding the required B gain contradicts the scoped claim.

## MR-H4 — Semantic HTML remains important for HTML consumers

- **Support:** Google documents HTML acquisition/rendering; WHATWG and WCAG define web semantics and accessibility requirements.
- **Counterevidence:** Google says perfect semantic HTML is not required for its Search understanding; consumers may ignore semantics or use other inputs.
- **Unknown:** which consumers use which signals and whether any change improves extraction.
- **Test / falsify:** inventory verified client requests and compare matched semantic/generic pages in HTML-only clients. The stronger claim that semantics help a given extractor is contradicted if a prespecified meaningful gain is excluded. The descriptive existence of HTML consumers is not an experiment on retrieval effects.

## MR-H5 — Synchronized representations broaden machine access

- **Support:** different interfaces can serve clients with different supported formats; Cloudflare documents an opt-in Markdown response capability.
- **Counterevidence:** added URLs can duplicate, diverge, expose unintended content, or be ignored; Google Search says `llms.txt` is not a special Search input.
- **Unknown:** actual client selection and operational cost.
- **Test / falsify:** measure successful access and consumption across a declared client set, including stale/unpublished revisions. If coverage does not increase by a predefined margin or consistency fails its gate, the scoped deployment hypothesis is contradicted.

## MR-H6 — Markdown cannot fully replace modern HTML

- **Support:** CommonMark syntax and HTML/WCAG define different expressive and interactive capabilities; Markdown can contain raw HTML or extensions, whose support varies.
- **Counterevidence:** Markdown can preserve much textual content, links and image descriptions, and renderers can emit HTML.
- **Unknown:** which capabilities a particular dialect, conversion and consumer retain.
- **Test / falsify:** compare a declared plain-Markdown dialect and HTML against a fixture capability matrix including forms, accessible names/states and complex tables. If the chosen Markdown stack reproduces all specified semantics and interaction behavior, reject this claim for that bounded stack; do not generalize to all dialects.

## MR-H7 — Content-model quality may matter more than output format

- **Support:** typed content, stable references and complete publication mapping can make multiple outputs consistent; this is architectural reasoning, not a measured effect.
- **Counterevidence:** a rich model can be serialized poorly; a strong HTML extractor may preserve relationships absent from a weak serializer.
- **Unknown:** definitions of model quality, transfer across content types and relative effect size.
- **Test / falsify:** add a separately powered factorial contrast: high/low model completeness × HTML/Markdown output, with facts and downstream pipeline controlled. Compare preregistered effect sizes and interactions; a model effect reliably smaller than a prespecified format effect contradicts the scoped hypothesis. A/B/C alone cannot isolate model quality.
