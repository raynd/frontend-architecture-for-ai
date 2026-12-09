---
title: Technical Notes
description: Free-form notes on tools, standards, parsing, and technical behavior.
---

Use this page as an index. Add dated Markdown notes under `03-notes/technical/` as tools, standards, or system behavior are investigated.

For each note capture:

- Date, topic, and stable source or documentation link.
- Exact version, configuration, environment, and reproduction steps where relevant.
- Direct observation separately from interpretation or generalization.
- Known limitations and the next validation step.

No system-specific technical claims have been validated in this workspace yet.

## 2026-12-03 — Appraisal of a proposed HTML extraction benchmark

**Source:** User-provided transcript of a [shared ChatGPT conversation](https://chatgpt.com/share/6b1123e8-3c50-83eb-aac3-4cd2176fd7ea). The shared page returned only a landing page in this environment; this appraisal uses the transcript supplied directly by the user. It is an AI-generated proposal, not primary evidence or an executed benchmark. Its illustrative percentages and anticipated outcomes are not project results.

### Core proposal and fit

The conversation proposes comparing equivalent content in legacy and modern implementations across HTML/DOM complexity, extraction, structural preservation, token overhead, crawler activity, and downstream answers or citations. It suggests separately reporting extraction quality, HTML efficiency, and AI retrieval rather than combining them into a single score.

[EXP-006](/en/05-experiments/exp-005/) already provides the relevant one-page, bundled architecture comparison. Its primary scope ends at extraction and document representation; it does not measure retrieval, answer quality, citations, or AI visibility. The transcript's assumption that two static, content-identical websites already exist is **not verified** here. Page selection, permissions, reconstruction, parity, tools, and execution remain pending under the existing protocol.

### Assessment of suggested measurements

| Proposal                               | Appraisal and possible use                                                                                                                                                                                                                                                                                                                                   |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| HTML size, elements, depth and classes | Useful descriptive candidates. Freeze whether HTML size is response bytes or serialized bytes, transfer compression, encoding, and snapshot. Report element and other node counts separately, with the root/depth convention. A count of classes is not evidence that BEM or utility CSS harms extraction. EXP-006 already defines element counts and depth. |
| Wrapper ratio and class density        | Candidate measures only: predefine numerator, denominator, tree scope, repeated versus distinct classes, and zero-denominator handling. Textless elements can support layout, accessibility, or behavior; they are not automatically unnecessary wrappers. Use EXP-006's reviewer rubric before claiming a wrapper is removable.                             |
| Extraction precision, recall and F1    | Retain EXP-006's frozen primary/context/boilerplate/unknown annotations and occurrence alignment. Report token and block measures, denominators, and tool failures separately. The transcript's example numbers are hypothetical; they are not evidence of an architecture advantage.                                                                        |
| Heading, list and table relationships  | Evaluate against annotated reference relationships and report each metric and denominator separately. A generated answer or a combined “semantic extraction score” is not required for EXP-006; a flattened table is not proof that header–cell associations survived.                                                                                       |
| HTML tokens and content/noise          | Optional exploratory measurement, not a selected primary outcome. Keep raw HTML, extracted output, and annotated body-text units separate. Define a tokenizer and version, encoding, input bytes/text, category boundaries and denominators before comparison. Markup can convey useful structure; legal and supporting text may be context-dependent.       |

EXP-006's whitespace-delimited token occurrences are for extraction alignment, **not** LLM subword tokens. A future model-token estimate must use its own pinned tokenizer and must not be presented as a provider's actual processing, billing, or context usage. Token counts of separately tokenized parts need not add up to the count for the whole HTML string; raw-minus-content or a proposed content/noise ratio is meaningful only with an explicit, reproducible partition and a declared counting method. Report raw counts and uncertainty instead of inventing a composite efficiency score.

### Pipelines and causal limits

- [Playwright](https://playwright.dev/docs/intro) is a browser automation/capture tool, not a main-content extractor. Separate the initial response, rendered DOM, and extractor output; use the same frozen snapshot per comparison where supported.
- [Trafilatura](https://trafilatura.readthedocs.io/en/latest/corefunctions.html) documents extraction from supplied HTML and configurable output. [Mozilla Readability](https://github.com/mozilla/readability) is an additional **optional candidate**, not an approved replacement or extra requirement. A parser/plain-text baseline is distinct from a main-content extractor. Before adding any tool, assess offline input, output formats, options, versions, licensing, and a synthetic-fixture pilot. Tools and failures remain separately reported.
- The legacy-to-modern comparison changes several factors at once. Do not assign an observed difference to wrapper count, depth, classes, CSS, or semantics individually. A later matched contrast may change one factor at a time; depth and wrapper count can be coupled, and CSS/visibility and tree shape must be checked. [EXP-001](/en/05-experiments/exp-001/) now compares composite architectures and does not isolate a semantic-element effect. No numerical depth threshold is prescribed.
- Multiple extractors help reveal tool-specific differences, but they do not represent all AI systems or prove independent pipelines: tools may share algorithms or fallbacks. One page supports a descriptive case, not a population-wide benchmark claim.

### Separate follow-up questions

**Crawler access:** A separate authorized live study could examine sanitized server logs, status codes, URLs, and timing. User-agent strings can be spoofed; use each provider's current verification guidance and IP ranges where available. Frequency alone is not a content-quality or visibility measure. [OpenAI's crawler documentation](https://developers.openai.com/api/docs/bots) distinguishes OAI-SearchBot and GPTBot purposes, while noting that one crawl's results may serve both use cases. This is provider documentation, not evidence about the case.

**Retrieval and answers:** Query sets, indexes, domains, timing, models, scoring, repeated trials, and source-attribution rules would require a separately approved design. Domain and index effects confound live A/B comparisons. Local saved HTML can control extraction inputs but cannot test public indexing or visibility. See [EXP-005](/en/05-experiments/exp-004/) for proposed downstream research.

**Unresolved decisions:** Whether to add Readability, model-token counts, or later isolated contrasts remains open. The transcript's Python toolchain, dashboard, database, named benchmark, composite scores, and live provider tests are not adopted by this note. EXP-006's page, legal/client permissions, source retention, protocol, and toolchain approval gates remain unchanged; no capture or experiment has been performed as part of this appraisal.
