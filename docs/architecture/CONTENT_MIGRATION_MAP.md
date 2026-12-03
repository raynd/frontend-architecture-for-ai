# Content Migration Map

**Status:** original migration proposal against the 2026-12-03 audit baseline. The navigation-first plan was subsequently approved and implemented; see [PROJECT_MAP.md](../../PROJECT_MAP.md) for the current structure. Every row below covers **both** `src/content/docs/en/` and `src/content/docs/de/` with the exact same relative path. There are 73 baseline rows, each representing two source files. Target paths are relative to each locale root; `REWRITE` means revise **in place**. `KEEP` permits link/navigation updates without moving or changing the record's meaning.

Actions: **KEEP** retain canonical location; **MOVE** relocate; **MERGE** consolidate with another record; **SPLIT** extract independently maintained portions; **REWRITE** revise an existing page in place; **ARCHIVE** retain as historical material; **CREATE** add a new page. This conservative initial proposal uses no MOVE/MERGE/SPLIT/ARCHIVE: potential overlap is resolved through explicit ownership and links, not deletion. All targets below are the same as their source unless explicitly stated.

## Dashboard and foundation

| Existing path                        | Action  | Target | Reason, dependencies and risk                                                                                          |
| ------------------------------------ | ------- | ------ | ---------------------------------------------------------------------------------------------------------------------- |
| `index.mdoc`                         | REWRITE | same   | Correct four/five experiment and evidence summaries; preserve Markdoc tags, status semantics, links and locale parity. |
| `01-foundation/index.md`             | KEEP    | same   | Lifecycle/project overview; link Knowledge map.                                                                        |
| `01-foundation/approach.md`          | KEEP    | same   | Lifecycle stages and stable IDs; retain gates.                                                                         |
| `01-foundation/literature-search.md` | KEEP    | same   | Draft, unrun screening protocol; no invented search.                                                                   |
| `01-foundation/methodology.md`       | KEEP    | same   | Canonical research methodology; distinguish it from evaluation navigation.                                             |
| `01-foundation/motivation.md`        | KEEP    | same   | Motivation, not evidence.                                                                                              |
| `01-foundation/objectives.md`        | KEEP    | same   | Existing research objectives; any expansion requires researcher review.                                                |
| `01-foundation/problem-statement.md` | KEEP    | same   | Problem and inference boundary.                                                                                        |
| `01-foundation/questions.md`         | KEEP    | same   | RQ1–RQ5 and revision history; do not renumber.                                                                         |
| `01-foundation/scope.md`             | KEEP    | same   | Boundaries; changes to scope require explicit decision.                                                                |
| `01-foundation/terminology.md`       | KEEP    | same   | Measurement terms; link canonical glossary.                                                                            |

## Literature

| Existing path                              | Action | Target | Reason, dependencies and risk                                                                          |
| ------------------------------------------ | ------ | ------ | ------------------------------------------------------------------------------------------------------ |
| `02-literature/index.md`                   | KEEP   | same   | Canonical paper register; retain source IDs, versions, publication caveats and targeted-review status. |
| `02-literature/evaluation.md`              | KEEP   | same   | Literature questions; distinguish from experimental metrics.                                           |
| `02-literature/geo-aeo.md`                 | KEEP   | same   | Source-search theme, not a factual ranking guide.                                                      |
| `02-literature/html-content-processing.md` | KEEP   | same   | Canonical sourced processing discussion; knowledge map links rather than copies.                       |
| `02-literature/html-vs-plain-text.md`      | KEEP   | same   | Representation trade-offs and HtmlRAG limitations.                                                     |
| `02-literature/rag-retrieval.md`           | KEEP   | same   | Sparse literature research theme; expand only after appraisal.                                         |
| `02-literature/rendering-crawling.md`      | KEEP   | same   | Literature-review questions, distinct from provider-access notes.                                      |
| `02-literature/semantics-dom.md`           | KEEP   | same   | Indirect SimpDOM/DOM-LM appraisal pointers.                                                            |
| `02-literature/structured-data.md`         | KEEP   | same   | Literature-review questions; do not imply consumer use.                                                |

## Notes and paper records

| Existing path                              | Action | Target | Reason, dependencies and risk                                                                                                                          |
| ------------------------------------------ | ------ | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `03-notes/index.md`                        | KEEP   | same   | Notes entry point; add links to domain maps.                                                                                                           |
| `03-notes/ai-search-provider-access.md`    | KEEP   | same   | Canonical dated provider statements and unknowns; preserve source/product scopes.                                                                      |
| `03-notes/architecture-observations.md`    | KEEP   | same   | Observation template; do not manufacture observations.                                                                                                 |
| `03-notes/crawlers-content-acquisition.md` | KEEP   | same   | Existing conceptual and acquisition source; retain provenance and headings/fragments. Consider splitting only after actual growth and a redirect plan. |
| `03-notes/ideas-questions.md`              | KEEP   | same   | Untriaged research ideas.                                                                                                                              |
| `03-notes/meeting-notes.md`                | KEEP   | same   | Meeting template/index.                                                                                                                                |
| `03-notes/paper-notes.md`                  | KEEP   | same   | Canonical paper-note index and template; fix sidebar visibility separately.                                                                            |
| `03-notes/paper-notes/dom-lm.md`           | KEEP   | same   | PAPER-003 appraisal; preserve all claim boundaries and URL.                                                                                            |
| `03-notes/paper-notes/htmlrag.md`          | KEEP   | same   | PAPER-001 appraisal; preserve version and counterexamples.                                                                                             |
| `03-notes/paper-notes/simpdom.md`          | KEEP   | same   | PAPER-002 appraisal; preserve version and publication uncertainty.                                                                                     |
| `03-notes/research-journal.md`             | KEEP   | same   | Journal index.                                                                                                                                         |
| `03-notes/research-journal/2026-11-04.md`  | KEEP   | same   | Historical entry; append corrections instead of rewriting history.                                                                                     |
| `03-notes/technical-notes.md`              | KEEP   | same   | Dated benchmark appraisal; preserve existing EXP-005 fragment link.                                                                                    |
| `03-notes/templates/journal-entry.md`      | KEEP   | same   | Journal template and existing links.                                                                                                                   |

## Hypotheses

| Existing path              | Action  | Target | Reason, dependencies and risk                                                                                        |
| -------------------------- | ------- | ------ | -------------------------------------------------------------------------------------------------------------------- |
| `04-hypotheses/index.md`   | REWRITE | same   | Correct blanket “no appraised literature” statement; keep all six Proposed.                                          |
| `04-hypotheses/h-001.mdoc` | KEEP    | same   | H-001, Proposed/D; indirect PAPER-002/003 are not confirmation.                                                      |
| `04-hypotheses/h-002.mdoc` | KEEP    | same   | H-002, Proposed/D; preserve EXP-001/004 relationships.                                                               |
| `04-hypotheses/h-003.mdoc` | KEEP    | same   | H-003, Proposed/D; EXP-002.                                                                                          |
| `04-hypotheses/h-004.mdoc` | KEEP    | same   | H-004, Proposed/D; EXP-003.                                                                                          |
| `04-hypotheses/h-005.mdoc` | REWRITE | same   | Clarify HtmlRAG's existing indirect context without implying direct validation; retain H-005 Proposed/D and EXP-004. |
| `04-hypotheses/h-006.mdoc` | REWRITE | same   | Clarify HtmlRAG's existing indirect context without implying direct validation; retain H-006 Proposed/D and EXP-004. |

## Experiments and method

| Existing path                       | Action  | Target | Reason, dependencies and risk                                                                                                                        |
| ----------------------------------- | ------- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `05-experiments/index.md`           | KEEP    | same   | Five proposed experiments and shared methods.                                                                                                        |
| `05-experiments/analysis-plan.md`   | KEEP    | same   | Canonical pre-run planning template.                                                                                                                 |
| `05-experiments/design.md`          | KEEP    | same   | Shared experimental principles.                                                                                                                      |
| `05-experiments/environments.md`    | KEEP    | same   | Environment record template.                                                                                                                         |
| `05-experiments/exp-001.mdoc`       | KEEP    | same   | EXP-001 matched semantic contrast; do not merge with EXP-005.                                                                                        |
| `05-experiments/exp-002.mdoc`       | KEEP    | same   | EXP-002 rendering; retain stages and external-observation limits.                                                                                    |
| `05-experiments/exp-003.mdoc`       | KEEP    | same   | EXP-003 separate format and information-content contrasts.                                                                                           |
| `05-experiments/exp-004.mdoc`       | REWRITE | same   | Clarify HtmlRAG is adjacent indirect context, not a directly supportive experiment or project finding; retain declared pipeline and Proposed status. |
| `05-experiments/exp-005.mdoc`       | KEEP    | same   | EXP-005 case-study scope, consent, parity, restricted data and approval gates.                                                                       |
| `05-experiments/metrics.md`         | KEEP    | same   | Canonical candidate outcome measures and denominators.                                                                                               |
| `05-experiments/reproducibility.md` | KEEP    | same   | Reproduction and privacy checklist.                                                                                                                  |
| `05-experiments/results.md`         | KEEP    | same   | Empty results index; no unrun results.                                                                                                               |
| `05-experiments/test-cases-data.md` | KEEP    | same   | Dataset and test-case template.                                                                                                                      |

## Evidence and guidelines

| Existing path                            | Action  | Target | Reason, dependencies and risk                                                                                |
| ---------------------------------------- | ------- | ------ | ------------------------------------------------------------------------------------------------------------ |
| `06-evidence/index.md`                   | REWRITE | same   | Distinguish two existing C assessments from absent project findings; preserve A–D definitions.               |
| `06-evidence/conclusions.md`             | KEEP    | same   | No project conclusions yet.                                                                                  |
| `06-evidence/contradictions.md`          | KEEP    | same   | Preserve register and appraisal requirements.                                                                |
| `06-evidence/gaps.md`                    | KEEP    | same   | Preliminary gaps, not completed review findings.                                                             |
| `06-evidence/key-findings.md`            | KEEP    | same   | FIND record template; no invented finding.                                                                   |
| `06-evidence/limitations.md`             | REWRITE | same   | Correct “no primary literature appraised”; retain real limitations and absence of experiments.               |
| `06-evidence/matrix.md`                  | KEEP    | same   | Preserve two claim-specific C rows, citations, counterexamples and scope.                                    |
| `07-guidelines/index.md`                 | REWRITE | same   | Reconcile `G-###` versus `FE-###` only after deciding future-ID convention; keep recommendations unapproved. |
| `07-guidelines/accessibility.md`         | KEEP    | same   | Standards/conformance and GEO claims remain distinct.                                                        |
| `07-guidelines/content-architecture.md`  | KEEP    | same   | Candidate questions; EXP-004.                                                                                |
| `07-guidelines/entities.md`              | KEEP    | same   | Entity/provenance questions.                                                                                 |
| `07-guidelines/extractability.md`        | KEEP    | same   | Extraction/retrieval scope and attribution.                                                                  |
| `07-guidelines/performance.md`           | KEEP    | same   | Performance is not automatically a GEO effect.                                                               |
| `07-guidelines/rendering.md`             | KEEP    | same   | Rendering candidates; EXP-002.                                                                               |
| `07-guidelines/semantics-dom.md`         | KEEP    | same   | Preserve unapproved principle, bilingual examples and indirect source caveats.                               |
| `07-guidelines/structured-data.md`       | KEEP    | same   | Structured data candidates; EXP-003.                                                                         |
| `07-guidelines/templates/guideline.mdoc` | KEEP    | same   | Preserve evidence/priority distinction; ID naming decision pending.                                          |
| `07-guidelines/validation.md`            | KEEP    | same   | Validation candidates, not a finalized suite.                                                                |

## Reference and proposed new pages

| Existing path              | Action | Target | Reason, dependencies and risk                                      |
| -------------------------- | ------ | ------ | ------------------------------------------------------------------ |
| `13-reference/glossary.md` | KEEP   | same   | Central definitions; preserve existing heading IDs and deep links. |

| Source          | Action | Target per locale                        | Reason and dependency                                                                  |
| --------------- | ------ | ---------------------------------------- | -------------------------------------------------------------------------------------- |
| No current page | CREATE | `knowledge/index.md`                     | Curated entry point; requires approved domain model and paired translations.           |
| No current page | CREATE | `knowledge/ai-systems.md`                | Routes readers to existing provider/retrieval sources; no invented provider internals. |
| No current page | CREATE | `knowledge/website-architecture.md`      | Routes to HTML, content, implementation and quality without duplicating guidance.      |
| No current page | CREATE | `knowledge/processing-and-evaluation.md` | Links acquisition, processing, representation and separate measurement stages.         |

## Repository-wide documentation and configuration

| Existing file                                                                                                             | Action  | Target and dependencies                                                                                                                           |
| ------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `README.md`                                                                                                               | REWRITE | same; correct pinned versions, populated records and navigation once implementation is approved. Keep one English README.                         |
| `PROJECT_MAP.md`                                                                                                          | REWRITE | same; refresh current counts, sidebar and route inventory without altering historical changelog entries.                                          |
| `PROJECT_CHANGELOG.md`                                                                                                    | KEEP    | same; append a dated migration entry only after implementation, never rewrite history.                                                            |
| `astro.config.mjs`                                                                                                        | REWRITE | same; after approval add localized Knowledge navigation and make all three paper notes discoverable; do not assume autogenerated explicit groups. |
| `src/content.config.ts`, `markdoc.config.mjs`                                                                             | KEEP    | same; existing schemas suffice unless a reviewed requirement demands a change.                                                                    |
| `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`                                                                   | KEEP    | same; no dependencies or toolchain change required.                                                                                               |
| `src/components/`, `src/styles/`, `src/content/i18n/`, `src/pages/`, `public/`, `.github/`, `.husky/`, other root configs | KEEP    | no redesign required; verify any actual sidebar/localization impact before changing.                                                              |
| Ignored `subject-of-research-exp-005/`                                                                                    | KEEP    | preserve private local captures and ignore policy; do not inspect or publish proprietary material.                                                |

Preserve all old URLs under this initial proposal. If later moves are approved, enumerate each old/new URL and heading fragment for both locales and validate host-specific redirects before removing a route.
