# Project Changelog

Summary of changes since project initialization.

> **Source of this changelog.** Phases 1–7 below preceded the initial commit and were reconstructed from documented work history. The initial commit is now `899d7c9` (`Initial commit: bilingual research workspace`) on `main`, pushed to [raynd/research-fe-arch-guide](https://github.com/raynd/research-fe-arch-guide). Subsequent local changes can be compared against that baseline. No Git history was rewritten.

---

## Research introduction and system landscape — 2026-12-10

- Added paired English/German research introductions covering motivation, scope, system-dependent acquisition routes, failure points, inference limits and evidence types. The homepage remains a dashboard and links to the full introduction.
- Expanded Knowledge with a taxonomy of external information systems, alternative acquisition paths and a conceptual—not mandatory—processing model, plus a dedicated GEO and AI visibility topic. Updated the three existing domain maps to cross-link these pages and clarify task-specific DOM complexity, noise and content-to-noise measurement.
- Added aligned glossary entries for DOM complexity, DOM noise, content-to-noise ratio, entity–attribute relationship, product feed, comparison portal, content normalization and AI visibility. Recorded provider-specific source claims and limitations in the topic pages; Dynamic Yield Shopping Muse is identified explicitly, with upstream feed acquisition left unknown.
- Reviewed H-001–H-007 and EXP-001–EXP-006. No existing research-object IDs, routes, statuses or evidence levels were changed; H-003 remains deferred, H-007 remains consolidated into H-006, and no new GEO hypothesis or experiment was added. EXP-006's reported Swiss Life audit score of 13 remains unverified observational motivation, not a baseline or evidence.
- Documentation and source pages updated in both locales; sidebar, indexes, homepage, README and project map reflect the new structure. `pnpm run validate` passed (Biome, Prettier, Astro diagnostics with 0 errors/warnings/hints, and production build). The build generated 181 pages; sitemap generation was skipped because `SITE_URL` is unset. A generated HTML audit checked 21,664 internal routes/fragments with no broken targets; 90 source paths per locale matched, and H-001–H-007 / EXP-001–EXP-006 statuses and evidence classifications matched across EN/DE. No experiments, audits, live-site requests or browser interaction tests were run.
- Remaining: researcher approval of any external GEO study's named system, acquisition path, query/page sample, observation period and outcome definition. The original Swiss Life audit report and its provider/version, date, scale/direction, category weights, operational definition, evaluated pages and source representation are unavailable.

## Research programme alignment — 2026-12-09

- Reviewed bilingual H-001–H-007 and EXP-001–EXP-006. H-003 remains distinct but deferred pending a controlled hierarchy/association design. H-007's retrieval claim is consolidated into H-006 as a separately assessed prediction; its original record, ID, route, Planned status and evidence level D remain intact.
- Removed the duplicate structured-data arm from EXP-002 and retained the equivalent-facts JSON-LD comparison in EXP-004. Clarified EXP-005's preservation primary outcome, secondary retrieval outcome and experimental units; EXP-006 is a conditional descriptive follow-up with source-dependence safeguards.
- Updated the bilingual records, indexes, dashboards, knowledge maps, provisional guideline links, shared data/environment notes, README and project map. Corrected EXP-001's current modern port to 3100. Existing routes, historical entries and evidence levels are unchanged; no experiment, finding or approved guideline was created.
- Validation: `pnpm run validate` passed; sitemap generation was skipped because `SITE_URL` is unset. A generated-site audit resolved 20,407 internal links/fragments and 242 research-ID link labels, matched 87 routes per locale, and preserved all 176 prior built routes and heading IDs. Canonical record IDs, slugs, statuses and evidence values matched the prior records and across locales. This does not verify deployment hosting.
- Remaining: researcher review of consolidated predictions, fixture and outcome definitions, content parity, tool feasibility, permissions, pre-run analysis and the deferred H-003 design.

## Canonical research filenames — 2026-12-09

- Renamed bilingual hypothesis and experiment files to their current short canonical IDs. Explicit localized frontmatter slugs preserve the previously approved routes and their original subjects; source-file links and the project map now point to the renamed files. Numbered website routes may still differ from the IDs and filenames.

## Archive removal and research navigation ordering — 2026-12-09

- Removed the historical `docs/architecture/` audit and migration map at the researcher's request. Earlier entries below describe their status at the time, not their current availability.
- Listed hypotheses and experiments explicitly in the localized Starlight navigation so canonical IDs appear in order while existing routes and shared experiment pages remain unchanged.

## Semantic relationship study and stable-route ID migration — 2026-12-09

- Added bilingual planned H-002 and EXP-002 for a controlled synthetic study of semantic markup, product boundaries, structured data and entity–attribute preservation, with separate downstream retrieval and answer evaluation. H-002 remains evidence level D; no experiment was executed, no site content captured and no findings recorded.
- Current canonical IDs changed while the original bilingual files and routes retained their subjects: H-002→H-003, H-003→H-004, H-004→H-005, H-005→H-006, H-006→H-007; EXP-002→EXP-003, EXP-003→EXP-004, EXP-004→EXP-005, EXP-005→EXP-006. H-001 and EXP-001 remain unchanged. The new records use descriptive routes. Updated current cross-references, indexes, dashboards, README and project map. Historical entries below and the architecture audit retain their original IDs.
- Old numbered URLs still identify their original subjects under their new IDs; they cannot also resolve to the new subjects. No redirect or deployment origin was added. Actual hosting behavior remains unverified. Confirmatory sample size, tooling, analysis details, annotation and any optional real-world capture require researcher approval.
- Validation: `pnpm run validate` passed, with the expected missing-`SITE_URL` sitemap warning. A generated-site check resolved 20,381 internal links/fragments, matched 87 routes per locale and retained heading IDs on 22 previously generated hypothesis/experiment pages. Hosting behavior was not tested.

## Web scraping terminology — 2026-12-08

- Introduced web scraping as a practical acquisition and processing context in the bilingual research introduction, methodology, H-001, EXP-001, acquisition and literature notes, and provisional semantic-structure guideline. Added aligned glossary entries distinguishing scraping, fetching, information extraction, semantic extraction and AI comprehension from crawling, parsing and content extraction.
- Retained the existing research questions, experiment scope and statuses, H-001 evidence level D, and literature limitations. No experiment was executed, new finding created, or recommendation approved.
- Validation: `pnpm run validate` passed (171 built pages; sitemap skipped without `SITE_URL`). A built-site check resolved 19,549 internal anchor links and fragments across 172 HTML files and verified the requested glossary terms in both locales.

## EXP-001 harness preparation — 2026-12-08

- Expanded the previously unspecified five-pair scope to the six corresponding local routes with researcher approval; both sites returned HTTP 200 for each route. Approved the modern endpoint on port 3100 rather than the originally documented port 3001. Route correspondence does not establish content parity.
- Added the pair manifest, preliminary structural measurement tool and synthetic tests; installed an isolated local Python environment and browser. Added a project-local Python testing skill. Acquisition, extraction, semantic analysis, comprehension and evaluation remain unimplemented; no experiment was run and no research findings were produced.
- Documented the proposed harness phases, provenance and scoring contracts, review gates and unresolved decisions in both EXP-001 records; synchronized related bilingual references, READMEs and project map. Existing research IDs, statuses and evidence levels remain unchanged.

## Active HTML architecture research — 2026-12-08

- Merged [PR #2](https://github.com/raynd/frontend-architecture-for-ai/pull/2), including an expanded README research overview and synchronized English/German research records and indexes.
- Established H-001 and EXP-001 as the active focus in preparation; H-002–H-006 and EXP-002–EXP-005 are Planned. No experiment has been executed or hypothesis validated.
- Expanded H-001 to address HTML architecture, extraction, signal-to-noise, entity and relationship preservation, and downstream content understanding. H-001 remains at evidence level D.
- Redesigned the EXP-001 protocol as a five-pair Swiss Life legacy/modern comparison, subject to content-parity verification. Its four dimensions are extraction quality, signal-to-noise, entity/relationship preservation, and downstream comprehension; structure and context are evaluated separately within the preservation dimension. The comparison is composite and does not isolate individual HTML factors.

## Multi-representation research project — 2026-12-03

- Added eight paired EN/DE research notes under `03-notes/research-projects/multi-representation/`: overview, technical background, provider access, AEM Cloud case study, experiment design, hypotheses, provisional recommendations and annotated sources.
- Connected the project to Research Notes, its localized sidebar and all three Knowledge maps; updated the project map. Existing research IDs, routes and statuses remain unchanged. `MR-H1`–`MR-H7` are local exploratory labels, not canonical hypotheses.
- The source review is targeted, not systematic; provider-specific documentation does not disclose all acquisition or retrieval behavior. The protocol is a draft: no dataset, experiment, findings or guideline approval was created. AEM generation and release workflows are proposed custom implementations, not verified native functionality.
- Validation: `pnpm run validate` passed (171 built pages; sitemap skipped without `SITE_URL`); 19,400 rendered internal links/fragments resolved, all 85 EN/DE paths matched, and the 16 project pages had the expected active sidebar links. This is not a browser, accessibility or provider benchmark; the existing 404 publication-metadata issue remains.

## Repository cleanup — 2026-12-03

- Standardized new hypothesis IDs on `H-###`, retaining all existing IDs, research links and routes. Updated the README, project map and both research approach pages.
- Removed the completed root review and rename reports; their validation scope, limitations and rename history remain summarized in this changelog and the project map. Historical audit and migration records remain under `docs/architecture/`.

## Architecture refinement and validation — 2026-12-03

- Reviewed the Knowledge/refactoring commit `d5e25ab`: it added four subject-map pages per locale, grouped Knowledge and Research workspace in `astro.config.mjs`, exposed paper appraisals, and updated the README, project map, changelog, research summaries and historical architecture records. No existing research route or ID was moved.
- Refined the README and project map; added a review report and repository name proposal (subsequently removed in the cleanup above). Extended the three bilingual domain maps with traceable research/guideline links and future-topic candidates; no subject page was added.
- Updated both guideline indexes and Markdoc templates to distinguish standards, evidence-supported recommendations and experimental candidates while retaining the existing evidence policy. No research result, approved guideline or status was introduced.
- Validation: `pnpm run validate` passed; the build produced 155 pages and Pagefind indexed 156 HTML files, with the expected missing-`SITE_URL` sitemap warning. An ad hoc rendered check found zero issues in 16,465 internal links/fragments and matching 77 EN/77 DE paths. Headless Chrome checked desktop/mobile navigation, keyboard/focus, locale switching, metadata on the AI systems page and search for the eight localized Knowledge pages. These targeted checks were not a full accessibility, visual or device audit.
- Remaining: research and experiment approval/execution, broader accessibility and browser coverage, a real deployment origin and the documented 404 metadata issue. The GitHub rename had already occurred before this review; no new rename was performed.

## Repository and project name — 2026-12-03

- Renamed the GitHub repository to `raynd/frontend-architecture-for-ai` and updated its description and local `origin` remote. GitHub Pages was not enabled, and no deployment URL was set.
- Updated the project title, bilingual dashboard branding and package name while retaining the existing generative-search research scope, research IDs, statuses and historical changelog entries.

## Root documentation cleanup — 2026-12-03

- Consolidated the refactoring's research agenda into the bilingual research-gaps pages and added durable architecture and evidence-handling conventions to the Copilot instructions and research agent.
- Kept the original repository audit and page-by-page migration map as historical records under `docs/architecture/`; removed the superseded root design, domain model, implementation plan and gap-analysis documents. Current project documentation remains in the README and project map.

## Knowledge navigation and research workspace — 2026-12-03

- Added four paired English/German Knowledge pages linking the external information ecosystem, website architecture, processing and evaluation to existing canonical research records. Grouped the lifecycle separately in the Starlight sidebar while keeping guidelines and reference distinct, and exposed all three paper appraisals in navigation.
- Corrected stale dashboard, hypothesis and evidence summaries, linked indirect HtmlRAG context without upgrading evidence, and aligned the guideline index with the existing `FE-###` template convention. Updated the README and project map. No research page was moved, no experiment was run and no guideline was approved.
- Preserved existing IDs, statuses and evidence classifications. The workspace remains local-first; production `SITE_URL` and EXP-005 permissions remain unresolved.

## AI acquisition and request architecture — 2026-12-03

- Extended the existing bilingual acquisition notes with conceptual lifecycle diagrams, retrieval approaches, APIs/connectors/MCP and llms.txt boundaries, and a critical appraisal of a researcher-supplied AI conversation.
- Added a dated, focused official-source recheck for OpenAI, Gemini API, Perplexity, Anthropic, and Google Search; preserved product boundaries and unknown internal implementations. Updated Research Notes links without adding pages or changing navigation.
- Mapped research questions to existing experiments; no project rename, new experiment, approved guideline, provider benchmark, or infrastructure was introduced.

## Extraction benchmark proposal appraisal — 2026-12-03

- Appraised the user-provided ChatGPT transcript in bilingual Technical Notes and linked it from EXP-005, separating useful metric and tool candidates from unverified assumptions and downstream follow-up ideas.
- Kept EXP-005's scope, approval gates, status, and measurements unchanged; no tools, captures, benchmark, or experimental results were added.

## Semantic structure as a candidate guideline — 2026-12-02

- Added a bilingual, explicitly unapproved candidate principle to the semantic HTML/DOM research area: evaluate document hierarchy and local relationships between related content while using semantic HTML only where it accurately fits.
- Added bilingual illustrative markup comparisons for heading hierarchy and label-value pairs; explicitly framed them as patterns to test, not demonstrated GEO/AEO optimizations.
- Linked PAPER-002 (SimpDOM) and PAPER-003 (DOM-LM), stated their evidence boundary, and clarified that EXP-005 cannot isolate the effect of an individual structural choice. No guideline was approved and no evidence or hypothesis status changed.

## DOM-aware extraction literature — 2026-12-02

- Added bilingual appraisals PAPER-002 (SimpDOM) and PAPER-003 (DOM-LM), registered both in the literature and Paper Notes indexes, and added a narrow synthesis and claim-level evidence rows.
- Recorded that both papers study learned models using DOM context or tree signals on benchmark extraction/QA tasks; neither tests a frontend architecture intervention or semantic HTML against generic markup. Evidence level C applies only to the indirect frontend claim; no findings, guidelines, or hypothesis statuses were changed.
- Linked the sources from the semantic HTML/DOM themes, processing notes, H-001/H-002, and proposed EXP-005. Updated the project map to 73 pages per locale (146 total; 120 Markdown and 26 Markdoc).
- The shared ChatGPT link returned only a generic landing page; its recommendations were not available to appraise. No source-site HTML was captured and no experiment was run.

## EXP-005 protocol refinement — 2026-11-20

- Clarified that the six questions are local to EXP-005 and corrected the framing of HtmlRAG as indirect downstream context, not a source for frontend implementation stages.
- Specified pending decisions for Variant B's implementation profile, metadata, consent/dynamic states, primary snapshots and output formats, text/block alignment, DOM versus extractor structure, semantic review, and run policy. Defined edge-case reporting for F1 and non-overlapping link/block scoring.
- Updated the README and both foundation approach pages to include the existing EXP-005 ID. Preserved Proposed status and all page-selection, permission, and execution gates; no page was selected or accessed, and no reconstruction, capture, or extraction was performed.
- Updated the project map scope. No historical changelog entries, shared experiment methodology, research IDs, findings, or hypothesis statuses were changed.

## Build warnings — 2026-11-20

- Replaced Starlight's missing 404 content entry with `src/pages/404.astro`, using `StarlightPage` and `disable404Route` to avoid a duplicate `/404` route. The generated `dist/404.html` contains navigation to both language dashboards.
- `pnpm run validate` passes without the missing-404 or route-conflict warning. The sitemap warning remains because no canonical deployment URL is configured; a test-only `SITE_URL=https://research.example.org` build generates the sitemap, but no production hostname was inferred or added. The repository has no configured GitHub Pages site, so set the actual deployment origin before publication.
- An origin-enabled test build confirmed the custom 404's canonical and language-alternate URLs still target ungenerated `/404/` routes; this remains a publication metadata issue and is recorded in `PROJECT_MAP.md`.

## EXP-005 — Legacy vs. modern content extraction case study — 2026-11-20

- Added paired English/German Markdoc records for proposed experiment EXP-005 and listed it in both experiment indexes. Linked the existing EXP-001 records to clarify that EXP-005 is a bundled architecture comparison, not an isolated semantic-HTML test. Related hypotheses H-001/H-002 remain Proposed; no new hypothesis or finding was created.
- Defined the one-page Variant A/B design, content-parity manifest, modern reconstruction requirements, capture metadata, separate source-HTML/rendered-DOM snapshots, Playwright protocol, Crawl4AI/Trafilatura candidates, visible-DOM baseline, ground-truth labels, token/block/structure/DOM measures, analysis and visualization safeguards, and an isolated private tooling layout for later review.
- The exact page URL is intentionally pending researcher/client approval. Checked only Swiss Life's public `robots.txt` on 2026-11-20; no page content, sitemap, or other website resources were fetched. The reported audit score of 13 remains unverified background, not evidence. No live crawl, screenshot, implementation, extraction run, dataset, dependency installation, or capture directory was created. Copyright/client approval, access terms, toolchain versions, offline-input feasibility, and audit provenance remain open.
- Updated the project map to 71 pages per locale (142 total; 116 Markdown and 26 Markdoc). No navigation configuration, lockfile, README, or research status was changed.
- Validation: `pnpm run validate` passed Biome, Prettier, Astro/TypeScript (0 errors, warnings, hints), and the production build (143 pages; 144 HTML files including redirect). Verified paired 18-section EXP-005 records, six RQs per locale, Proposed status, 142 routes, both experiment-index/sidebar links, and all 13,872 rendered internal documentation/fragment links. Existing warnings remain: no custom 404 content entry and sitemap skipped without `SITE_URL`.

## HTML semantics and document structure glossary — 2026-11-04

- Extended both existing glossary pages with 47 new terms each: 87 entries across eight categories. Expanded Semantic HTML and Heading Hierarchy without duplicating entries; retained all existing term names and fragments.
- Added document/landmark distinctions, heading semantics, tabular and other content structures, and native HTML/ARIA relationships. Kept canonical English term headings aligned while localizing descriptions, examples, field labels, and supporting headings.
- Added an eight-element comparison, a complete illustrative table with caption and row/column `scope`, and the five-stage source HTML → rendered DOM → cleaning → text conversion → retrieval distinction. Linked existing literature, architecture/technical notes, and PAPER-001; explicitly separated established semantics from unverified retrieval, visibility, or citation effects.
- Checked primary WHATWG and W3C WAI/ARIA references, including contextual header/footer roles, table associations, and accessible naming. No new research pages, navigation/configuration changes, IDs, dependencies, lockfiles, README files, or research-status changes.
- Updated the project map's glossary description and corrected the earlier additions' Git baseline to pushed commit `afbdea2`. Page counts remain 70 per locale, 140 total.
- Validation: `pnpm run validate` passed Biome, Prettier, Astro/TypeScript (0 errors, warnings, hints), and the production build. Verified 87 unique matching EN/DE term fragments, all original glossary headings, all requested terminology and entry fields, 25 HTML snippets per language, and the complete table's header scopes. All 13,440 rendered internal documentation/fragment links across 140 pages resolve. All 55 newly introduced source URLs/fragments resolve across 18 primary-source documents; EN/DE source sets match. Existing build warnings remain: no custom 404 content entry and sitemap skipped without `SITE_URL`.

## HtmlRAG, HTML processing, and AI content discovery — 2026-11-04

- Inspected actual `main` at `27bfa28` and preserved the uncommitted glossary/navigation/terminology/report work. `pnpm-lock.yaml` is present and tracked; no lockfile discrepancy, removal, restoration, or dependency change.
- Added five Markdown research pages per locale: `02-literature/html-content-processing.md`, `02-literature/html-vs-plain-text.md`, `03-notes/crawlers-content-acquisition.md`, `03-notes/ai-search-provider-access.md`, and `03-notes/paper-notes/htmlrag.md`.
- Checked that `PAPER-001` was unused, then registered HtmlRAG in both literature registers and Paper Notes indexes. Verified bibliographic metadata against publisher-deposited Crossref data and arXiv; appraised full-text arXiv v2 methods/results, including table-level counterexamples to blanket superiority. Kept published results, project interpretation, transfer limits, and open questions separate.
- Added native localized AI Content Discovery and Paper Notes sidebar groups, at no more than three levels. Preserved existing Architecture, Journal, Templates, Reference, URLs, and research IDs; the existing Paper Notes URL remains the template/index.
- Used official provider documentation for purpose-specific bots, Google-Extended, search tools, external search APIs, attribution, and an authorized connected-source example. Recorded review date and unknown internals; llms.txt remains a proposal, not an implemented recommendation.
- Updated research-note indexes, dashboards, and evidence-matrix introductions to reflect a targeted source appraisal without claiming systematic synthesis, new project findings, completed experiments, supported hypotheses, or validated guidelines.
- Project map now lists 70 pages per locale, 140 source pages (116 Markdown, 24 Markdoc). No schema, UI component, custom JavaScript, README, lockfile, or hook change.
- Validation: `pnpm run validate` passed Biome, Prettier, Astro/TypeScript (0 errors, warnings, hints), and the production build (141 reported pages; 142 HTML files including the redirect). All 140 documentation sidebars contain 70 unique locale-specific links, exactly one correct active link, correct localized research groups, and no more than three levels. All 12,888 internal documentation/fragment references resolve; both Paper Notes indexes link PAPER-001. All eight cited HtmlRAG section/table fragments exist in the primary-source HTML, and the five EN/DE page pairs share source links, research IDs, and section counts. Existing documentation paths and hypothesis/experiment files remain unchanged. Existing build warnings remain: no custom 404 content entry and sitemap skipped without `SITE_URL`.

## Glossary addition — 2026-11-04

- Added one bilingual `13-reference/glossary.md` page with 40 essential entries across seven categories. Entry headings use English technical terms in both locales; definitions, explanations, relevance, German equivalents, and field labels are localized. Each entry links related terms and reference sources.
- Added the native localized `13 — Reference` / `13 — Referenz` sidebar group. Existing URLs and research IDs remain unchanged; templates, technical notes, and the literature register are linked rather than duplicated into empty reference pages.
- Made the glossary the central technical reference; existing foundation terminology pages retain measurement/evidence vocabulary and link to it.
- Distinguished training crawlers, search crawlers, user-triggered access, and Google-Extended's product control token using official provider documentation checked on 2026-11-04. Marked llms.txt as a proposal and GEO/AEO language as scoped terminology, not evidence of efficacy.
- Updated the project map to 65 pages per locale, 130 source pages (106 Markdown, 24 Markdoc). No dependency, schema, component, hook, or research-status changes.
- Validation: `pnpm run validate` passed Biome, Prettier, Astro/TypeScript (0 errors, warnings, hints), and the production build (131 reported pages; 132 HTML files including the root redirect). Both glossaries have 40 unique matching English term headings and rendered fragment IDs, all six entry fields, and localized Reference navigation. All 226 internal documentation/fragment links in the glossaries and foundation terminology pages resolve. Existing warnings remain: no custom 404 content entry and sitemap skipped without `SITE_URL`.

## Pre-glossary baseline (Git view)

| Status                            | Paths                                                                                                                                   |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Initial commit                    | `899d7c9` (`Initial commit: bilingual research workspace`)                                                                              |
| Baseline commit                   | `27bfa28` (`docs(workflow): document lightweight trunk-based development`); local `main` and `origin/main` matched before glossary work |
| Modified (tracked, not committed) | none at the start of glossary work                                                                                                      |
| Deleted (tracked, not committed)  | none                                                                                                                                    |
| Untracked (`??`)                  | none                                                                                                                                    |
| Ignored                           | `node_modules/`, `dist/`, `.astro/`, `.notes/`, `*.log`, `.DS_Store`                                                                    |

---

## Phase 1 — Initial research workspace

**Added**

- Astro 7.4.5 + Starlight 0.42.8 + `@astrojs/markdoc` 2.1.2 + `@astrojs/starlight-markdoc` 0.7.0 project (`package.json`, `astro.config.mjs`, `markdoc.config.mjs`, `tsconfig.json`, `src/content.config.ts`).
- Information architecture `00`–`07`:
  - dashboard
  - research foundation
  - literature review
  - research notes, including a dated journal and template
  - hypotheses H-001–H-006
  - experiments EXP-001–EXP-004
  - findings & evidence
  - frontend architecture guidelines, including a guideline template
- Components `StatusBadge.astro`, `EvidenceBadge.astro`, and an initial dashboard component (later removed).
- `public/favicon.svg`.
- The literature register and findings matrix are intentionally empty. All hypotheses and experiments are marked _Proposed_, evidence level D.

**Dev dependencies:** `@astrojs/check`, `typescript`.

## Phase 2 — English/German internationalization

**Changed structure**

- Moved the English content to `src/content/docs/en/` and added a full German mirror under `src/content/docs/de/` (same relative paths, stable IDs).

**Configuration**

- `defaultLocale: 'en'` with `en`/`de` locales.
- Localized site title.
- German sidebar group labels.
- `site: process.env.SITE_URL`, which enables canonical URLs, `hreflang` and the sitemap only when the variable is set.

**Added**

- `src/content/i18n/en.json` and `de.json`.
- `README.de.md`.

**Unchanged by design:** research IDs, statuses and evidence levels. German pages pass localized `label`s to the shared Markdoc schemas.

## Phase 3 — Research strategy enhancements (EN + DE)

**Changed**

- Methodology: scoping-review protocol, causal chain, randomization, analysis rigor.
- Approach: lifecycle stage gates and the ID scheme `PAPER/HYP/EXP/FIND/FE-###`.
- Research questions: operationalization table; RQ5 framed as a synthesis question.
- Metrics.
- EXP-001–EXP-004: isolated contrasts, parity checks, candidate primary outcomes.
- Evidence index and matrix columns, the guideline template, the dashboard next steps and the experiments index.

**Added (paired EN/DE)**

- `01-foundation/literature-search.md`: draft protocol, marked as not yet run.
- `05-experiments/analysis-plan.md`: pre-registration-style analysis plan.

**Not changed:** hypothesis statements and evidence classifications. No citations or results were added.

## Phase 4 — AI agent guidance

**Added**

- `.github/skills/modern-web-guidance/`:
  - Google Modern Web Guidance `SKILL.md` and Apache-2.0 `LICENSE`, vendored unmodified at commit `341268561baaff256927c931ec8215dbd30e3cee`
  - `UPSTREAM.md` attribution
- `.github/copilot-instructions.md`: always-on repository rules.
- `.github/agents/frontend-research-architect.agent.md`: selectable custom agent.
- README sections (EN/DE) on the skill, telemetry opt-out and agent setup.

No project dependency was added; the skill's CLI is fetched on demand. Current project instructions use `pnpm dlx`.

## Phase 5 — Reusable grid/subgrid research cards

**Added**

- `src/components/ResearchCard.astro`
- `src/components/ResearchCardGrid.astro`
- `src/styles/layers.css`, which declares the cascade layer order
- `src/styles/components/research-card.css`

**Removed**

- `DashboardCard.astro` and `DashboardGrid.astro`
- The interim JavaScript "Show more" line-clamp toggle

**Changed**

- Design tokens moved into the `research.tokens` layer.
- The Markdoc tag `research-cards` was introduced.
- Redirect `/` → `/en/` added to `astro.config.mjs`.

## Phase 6 — Semantic, accessible dashboard

**Changed `markdoc.config.mjs`**

- Removed the default `<article>` document wrapper.
- Table node: `caption`, `scope`, row headers and `data-label`.
- New tags: `hero`, `section`, `nav`, `time`, `progress`, `terms`/`term`, `toggletip`, `research-card` validation.
- Removed the `dashboard` tag.

**Added**

- `src/components/Toggletip.astro` (Popover API).
- `src/styles/components/{badge,dashboard,data-table,toggletip}.css`.
- i18n key `research.popover.close`, with the `i18nSchema` extension in `src/content.config.ts`.

**Changed content**

- `en/index.mdoc` and `de/index.mdoc` were rewritten with structurally identical semantic markup.
- New status legend definitions in EN/DE. These need review by the researcher.

**Removed:** `src/components/ResearchDashboard.astro`.

**Fixed:** centred the main content next to the table of contents (`--sl-content-margin-inline: auto` in `custom.css`).

## Phase 7 — Architecture documentation

**Added:** `PROJECT_MAP.md` and `PROJECT_CHANGELOG.md`. No application code was changed.

---

## Summary of major configuration changes

| File                    | Change since initialization                                                                                                                  |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `astro.config.mjs`      | `SITE_URL`-driven `site`; `/` → `/en/` redirect; EN/DE locales; localized title and sidebar group labels; layered `customCss` list (7 files) |
| `markdoc.config.mjs`    | `starlightMarkdoc()` preset; document/table node overrides; 12 project tags with attribute validation                                        |
| `src/content.config.ts` | `docs` + `i18n` collections; i18n schema extended with one project key                                                                       |

## Dependencies

The initial dependency set was:

- `astro`
- `@astrojs/starlight`
- `@astrojs/markdoc`
- `@astrojs/starlight-markdoc`
- dev: `@astrojs/check`, `typescript`

Initially, `package-lock.json` and `pnpm-lock.yaml` coexisted. The consolidation below resolves this.

## Package manager consolidation

Committed as `ca53748`. The local `origin/main` reference still points to `899d7c9`; no push was performed during this review.

- Removed `package-lock.json`; retained `pnpm-lock.yaml` as the only dependency lockfile.
- Pinned pnpm `11.25.0` via `packageManager` in `package.json`.
- Updated English/German setup instructions, architecture documentation and agent instructions to use pnpm.
- Preserved the vendored Google skill unchanged; project instructions select `pnpm dlx` for on-demand CLIs.

## Technical stabilization review — 2026-11-04

Committed as `39d3071`.

- Inspected both commits and the current working tree. The npm lockfile was already deleted by `ca53748`; inspected its initial-commit version without restoring or deleting any lockfile.
- Confirmed pnpm `11.25.0` as authoritative (`packageManager`, existing lockfile and documented commands). The historical npm lockfile and pnpm importer declare the same direct dependencies.
- `pnpm install --frozen-lockfile` succeeded without modifying the lockfile or adding dependencies. This verifies installation consistency in the existing environment, not a clean-room installation.
- Restored separate German H-001 sections for supporting literature and existing evidence, including the missing instruction to add verified paper IDs. This is translation/template alignment only; the hypothesis, ID, status and evidence level are unchanged.
- Replaced raw subgroup names with localized Starlight groups: Research Journal/Forschungstagebuch and Templates/Vorlagen. Sections 03 and 07 now list their direct pages explicitly; subgroup contents remain autogenerated. All 64 routes per locale remain in the sidebar.
- Reviewed the status legend: EN/DE meanings agree and remain scope-limited. No status definitions or scientific claims changed; researcher approval remains outstanding.
- Confirmed Starlight's own sitemap integration and `SITE_URL`-controlled canonical/alternate generation. No second generator, JSON-LD or `llms.txt` was added.
- `pnpm run check`: 0 errors, 0 warnings, 0 hints. Both builds succeeded (129 pages reported).
- Test-origin build (`https://research.example.org`, temporary only): 128 sitemap URLs, 256 sitemap language alternates; correct self-canonicals, EN/DE/x-default alternates and HTML language on all 128 documentation pages. No broken documentation links or fragment targets; canonical status/evidence attributes match between locales.
- Warnings: the built-in 404 has no content entry; without `SITE_URL`, sitemap generation is skipped. The test-origin build also exposes four unresolved canonical/alternate targets on the built-in 404 page (`/404/`, `/en/404/`, `/de/404/`, with the English alternate repeated for x-default). These are not documentation navigation failures.
- Rebuilt without `SITE_URL` after verification: no test origin persists in configuration or final output. No Python tooling or additional dependencies were installed.

## Third-level sidebar navigation — 2026-11-04

- Confirmed native Starlight nesting through recursive `items`; existing Journal/Templates already provided three levels.
- Added Architecture/Architektur under Research Notes/Forschungsnotizen, containing the existing Architecture Observations and Technical Notes pages. The hierarchy is main area → subsection → individual page, shared by both locales.
- `sectionItems` now accepts group objects alongside section-relative page names. Starlight handles nested lists, disclosures, indentation, active-link highlighting and mobile behavior. No custom navigation component, CSS, JavaScript or dependency was added.
- No documentation content, source path, URL or stable research ID changed.
- Changed files: `astro.config.mjs`, `PROJECT_MAP.md`, `PROJECT_CHANGELOG.md`. The separate pending `.gitignore` change was preserved.
- `pnpm run check`: 0 errors, 0 warnings, 0 hints. `pnpm run build`: succeeded (129 pages); existing warnings about the missing custom 404 content entry and unset `SITE_URL` remain.
- Verified all 128 generated documentation sidebars: 64 locale-specific links each, no duplicates or missing routes, and exactly one correct `aria-current="page"` link, including dashboard, direct pages and third-level pages.
- Browser verification using existing external Playwright and system Chrome, against a production preview: EN/DE at 1440, 390 and 320 px passed three-level nesting, translated ancestor labels, increasing indentation, active styling, open active ancestors, Enter/Space disclosure, Tab/Shift+Tab traversal and Enter link navigation. Mobile menu opens with Enter and closes with Escape; no horizontal page overflow.
- Browser checks cover Chrome desktop and mobile-sized viewports, not physical devices or a screen-reader audit. Preview and temporary test files were removed after verification.

## Repository README consolidation — 2026-11-04

- Removed `README.de.md` and its link from `README.md`; bilingual site documentation remains unchanged.
- Added Shields.io badges for the project start date, research planning phase and workspace development status.
- Clarified that experiments have not been executed and research recommendations remain provisional.

## Code quality and Conventional Commits — 2026-11-04

- Added pinned dev dependencies: Biome `2.6.4`, Husky `9.1.7`, lint-staged `17.6.0`, commitlint CLI/config-conventional `21.2.4`, Prettier `3.9.10` and prettier-plugin-astro `1.1.2`.
- Selected Biome 2.6.4 because 2.6.5 was too recent for the active pnpm release-age policy. Removed the automatically generated exceptions and regenerated the tooling lockfile without weakening that policy.
- Added `biome.json`, `.prettierrc.json`, `.prettierignore`, `commitlint.config.mjs` and Husky hooks. `prepare` installs hooks after dependency installation.
- Pre-commit uses lint-staged: Biome safely fixes staged JS/TS, JSON and CSS; Prettier formats staged Astro, Markdown/Markdoc and YAML. File ownership does not overlap.
- Commit-msg requires Conventional Commits. Pre-push runs the complete lint, formatting, Astro/TypeScript and build pipeline (`pnpm run validate`).
- Applied a mechanical formatting baseline and import organization. All 24 Markdoc source ASTs remain equivalent to HEAD after excluding source locations and list-marker spelling. No hypotheses, statuses, evidence classifications or application behavior intentionally changed.
- Kept the vendored Google skill, generated artifacts, lockfile formatting and local notes outside formatter ownership. Biome's duplicate-property rule has two line-specific suppressions for existing progressive CSS subgrid fallbacks.
- Updated README and agent instructions. Hook behavior was exercised in an isolated temporary Git repository, including valid commits, staged TS/Astro formatting and rejection of invalid commit messages and invalid TypeScript.
- Frozen-lockfile installation and the actual pre-push validation passed: Biome, Prettier, Astro check (0 errors/warnings/hints) and production build (129 pages). A failing lint check also blocked the isolated pre-push test. Existing 404-entry and unset-`SITE_URL` build warnings remain.
- Hooks are local and bypassable. CI, branch protection and a permanent test suite remain unconfigured.

## Dependency review and updates — 2026-11-04

- Reviewed all 13 direct dependencies against registry latest versions, Node engine requirements and peer ranges; inspected transitive packages with `pnpm outdated --depth Infinity`.
- Updated TypeScript from 5.9.3 to exact-pinned 6.0.3, the latest supported release. Registry latest 7.0.2 is outside `@astrojs/check`'s `^5.0.0 || ^6.0.0` and Volar's `<7` peer constraints, so it was not forced.
- Retained Biome 2.6.4: 2.6.5 is newer but still blocked by the active pnpm release-age policy. The other 11 direct dependencies already match their latest registry tags.
- Refreshed transitive resolution within declared ranges using `pnpm update --depth Infinity`; no dependency overrides or policy exceptions were introduced.
- Final strict-peer installation and frozen-lockfile installation passed. `pnpm run validate` passed Biome, Prettier, Astro/TypeScript (0 errors, warnings or hints) and the 129-page production build. pnpm audit reported no known vulnerabilities. Existing 404-entry and unset-site build warnings are unchanged.

## Lightweight trunk-based workflow — 2026-11-04

- Reviewed branches, repository configuration, pinned pnpm dependencies/lockfile, Husky hooks, lint-staged, commitlint, Biome, Prettier, validation scripts, ignore rules and documentation. `README.de.md` was previously removed; the single English README remains authoritative for repository instructions.
- Confirmed `main` as the only local/remote branch and GitHub default. GitHub reports no classic branch protection or effective rules on `main`; no Actions workflow exists. Remote configuration was not changed.
- Documented direct commits on `main` for small, coherent research-content, evidence, reference, guideline and translation updates. Larger architecture/components/navigation, substantial refactoring, experimental tooling and work benefiting from review use short-lived branches and PRs to `main`.
- Documented temporary `feature/...`, `experiment/...`, `refactor/...` and `fix/...` naming, fast-forward synchronization, Conventional Commits, paired EN/DE traceability, no force-push to shared `main`, and cleanup after merge. No permanent branches or mandatory PRs for routine content edits.
- Preserved all dependencies, scripts and hooks unchanged. No duplicate gate, branch-enforcement hook or CI workflow was added.
- Verified in an isolated temporary Git repository: valid direct commits on `main`; lint-staged ignores invalid unstaged files; partial staging preserves unstaged content while formatting the index; invalid commit messages and staged syntax errors are rejected; pre-push rejects invalid source.
- Frozen-lockfile installation succeeded. The actual pre-push hook passed Biome, Prettier, Astro/TypeScript (0 errors, warnings or hints) and the 129-page build. Existing build warnings remain: no custom 404 content entry, and sitemap skipped without `SITE_URL`. Temporary test repositories and scripts were removed.

## Known open items

- Trunk-based workflow documentation is committed and pushed as `27bfa28`; the glossary addition is subsequent work.
- `SITE_URL` (production origin) is not configured.
- The built-in 404 emits canonical/alternate targets that do not correspond to generated routes.
- The researcher still needs to review the status legend wording.
