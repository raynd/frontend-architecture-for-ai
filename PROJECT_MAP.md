# Project Map — Frontend Architecture for AI

Technical overview of the current implementation, for architecture review and knowledge sharing.

- **Inspected:** architecture and documentation reviewed 2026-12-03; research records and IDs updated 2026-12-09.
- **Scope:** initial architecture inspection, updated after technical stabilization, EXP-006, targeted paper appraisals and the knowledge-navigation refactoring. Changes are recorded in `PROJECT_CHANGELOG.md`; historical test results below retain their original scope.
- **Toolchain:** Node.js 24.21.0; pnpm 11.25.0 is the selected package manager.
- **Historical context:** the changelog records the pre-refactoring audit and migration; current research gaps are maintained in the bilingual documentation.

> **Summary.** This is a **static documentation site**. All content lives as Markdown/Markdoc files in the repository, Astro + Starlight compile it to plain HTML/CSS/JS at build time, and any static file host can serve the `dist/` folder. There is **no backend server, no database, no API and no CMS**.

The current navigation separates **Knowledge** (AI systems, website architecture, acquisition/processing/evaluation), **Research workspace** (foundation through evidence), **Architecture Guidelines**, and **Reference**. Knowledge maps link to canonical records; guidelines are a separate provisional synthesis, not a second research register. Current validation and limitations are summarized below; earlier checks retain their historical scope.

**Validation (2026-12-03):** `pnpm run validate` passed with a missing-`SITE_URL` sitemap warning; 19,400 rendered internal links/fragments resolved, 85 locale paths matched in each language, and the 16 project pages had the expected active sidebar links. Earlier targeted headless Chrome checks covered desktop/mobile navigation, keyboard/focus, language switching, all eight localized Knowledge page searches and title/description presence on the bilingual AI systems page; those checks did not cover the new project pages. These are not a full accessibility, visual or device audit. The 404 publication metadata issue and broader accessibility/device testing remain open.

---

## 1. Project structure

### 1.1 Main directories

| Path                    | Purpose                                                                                              | Versioned         |
| ----------------------- | ---------------------------------------------------------------------------------------------------- | ----------------- |
| `src/content/docs/en/`  | English documentation pages (90 files), the default locale                                           | yes               |
| `src/content/docs/de/`  | German documentation pages (90 files), mirroring `en/` path by path                                  | yes               |
| `src/pages/404.astro`   | Custom static 404 page using Starlight's shared page layout                                          | yes               |
| `src/content/i18n/`     | Project-specific UI strings (`en.json`, `de.json`)                                                   | yes               |
| `src/content.config.ts` | Content collection definitions (`docs`, `i18n`)                                                      | yes               |
| `src/components/`       | Astro components rendered by Markdoc tags                                                            | yes               |
| `src/styles/`           | Layered CSS: layer order, tokens, base, and per-component files                                      | yes               |
| `public/`               | Static files copied unchanged (`favicon.svg`)                                                        | yes               |
| `.github/`              | Copilot repository instructions, a custom agent, and the vendored Google _Modern Web Guidance_ skill | yes               |
| `.agents/skills/`       | Project-local agent skills, including Python testing guidance                                        | yes               |
| `experiments/exp-001/`  | Six-pair manifest and preliminary structural measurement tool; the full harness is planned           | yes               |
| `research_resources/`   | Local experiment inputs, isolated environment and future captured artifacts                          | no (`.gitignore`) |
| `astro.config.mjs`      | Astro + Starlight configuration                                                                      | yes               |
| `markdoc.config.mjs`    | Markdoc nodes, tags, schemas and validation                                                          | yes               |
| `dist/`                 | Production build output (generated)                                                                  | no (`.gitignore`) |
| `.astro/`               | Generated content types and cache                                                                    | no (`.gitignore`) |
| `node_modules/`         | Installed dependencies (pnpm layout)                                                                 | no (`.gitignore`) |

### 1.2 Astro configuration (`astro.config.mjs`)

| Setting           | Value                                     | Effect                                                                                                                          |
| ----------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `site`            | `process.env.SITE_URL` (unset by default) | Absolute canonical URLs, `hreflang` and the sitemap are only produced when `SITE_URL` is set.                                   |
| `disable404Route` | `true`                                    | Disables Starlight's injected 404 route so the custom `src/pages/404.astro` route is used.                                      |
| `output`          | not set, so the default `static`          | Every route is pre-rendered to HTML. No server adapter is configured.                                                           |
| `redirects`       | `'/' → '/en/'`                            | In the static build this becomes `dist/index.html`, a `<meta http-equiv="refresh">` page with `noindex`. It is not an HTTP 301. |
| `integrations`    | `markdoc()`, `starlight({...})`           | Markdoc must be registered before Starlight.                                                                                    |

### 1.3 Starlight configuration

| Setting         | Value                                                                                                                                                                                                                                                                                                                                                              |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `title`         | Localized: EN “Frontend Architecture for AI”, DE “Frontend-Architektur für KI”                                                                                                                                                                                                                                                                                     |
| `description`   | “Evidence-based web and content architecture for the AI era.”; one English fallback meta description                                                                                                                                                                                                                                                               |
| `defaultLocale` | `en`                                                                                                                                                                                                                                                                                                                                                               |
| `locales`       | `en` (English), `de` (Deutsch). Both are prefixed, so URLs are `/en/…` and `/de/…`.                                                                                                                                                                                                                                                                                |
| `customCss`     | `layers.css`, `custom.css`, `components/{badge,dashboard,data-table,research-card,toggletip}.css`, in that order                                                                                                                                                                                                                                                   |
| `sidebar`       | Dashboard, Knowledge, Research workspace (sections 01–06), Guidelines and Reference. Knowledge and sections 03, 04, 05 and 07 explicitly list page slugs; Journal/Templates contents and other sections are autogenerated. Hypothesis and experiment records follow canonical ID order despite legacy route names. Page titles remain localized through Starlight. |

Starlight features in use without extra configuration:

- Pagefind full-text search, including the search `<dialog>`
- Language selector and theme selector
- Right-hand table of contents and mobile TOC
- Previous/next pagination
- Custom `/404.html` route rendered with Starlight's shared page layout
- `@astrojs/sitemap`, which Starlight enables automatically when `site` is set

**Nested sidebar navigation**

Starlight's native recursive `items` configuration groups lifecycle areas within Research workspace. Journal and Templates are autogenerated; Research Notes also groups architecture, acquisition, paper appraisals and the multi-representation research project:

```text
Research workspace / Forschungsarbeitsbereich
└── 03 — Research Notes / Forschungsnotizen
    ├── Architecture / Architektur
    │   ├── Architecture Observations / Architekturbeobachtungen
    │   └── Technical Notes / Technische Notizen
    ├── AI Content Discovery / KI-Inhaltserschließung
    │   ├── Crawlers & Content Acquisition
    │   └── AI Search Provider Access
    ├── Paper Notes / Paper-Notizen (index and PAPER-001–003)
    └── Multi-Representation Research Project / Forschungsprojekt Mehrfachrepräsentation
        └── Overview, background, providers, AEM, experiment, hypotheses, recommendations, sources
```

In `sectionItems['03-notes']` in `astro.config.mjs`, a group object has a `label`, `translations.de`, and locale-independent `items`. String entries remain section-relative page names; group objects are passed directly to Starlight. For example:

```js
{
  label: 'Architecture',
  translations: { de: 'Architektur' },
  items: ['03-notes/architecture-observations', '03-notes/technical-notes'],
}
```

No existing source page was moved. The existing `03-notes/paper-notes.md` remains the template/index at its unchanged URL. Paper Notes explicitly lists all three source appraisals; add new paper slugs to that group's `items`. Journal/Templates groups continue to discover nested pages automatically. The six Knowledge pages are explicitly listed in the sidebar and link to canonical records.

Starlight renders nested `<ul>` lists and `<details>/<summary>` disclosures, indents descendants, marks the active link with `aria-current="page"` and opens its ancestor groups. Its existing mobile sidebar and keyboard behavior are preserved. No custom component, CSS, ARIA tree role, JavaScript or dependency was needed.

### 1.4 Markdoc configuration (`markdoc.config.mjs`)

The file extends `starlightMarkdoc()`, which adds Starlight's built-in Markdoc tags such as `aside`, `tabs` and `card`, and Expressive Code fences.

**Node overrides**

| Node       | Change                                                                                                                                      | Reason                                                                                                                                          |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `document` | `render: null`                                                                                                                              | Removes Markdoc's default `<article>` wrapper. Starlight's `<main>` already wraps the page, and the extra `<article>` excluded the page `<h1>`. |
| `table`    | Adds a `caption` attribute. The transform adds `<caption>`, `scope="col"`, row headers (`<th scope="row">`) and `data-label` on body cells. | Accessible data tables; `data-label` drives the narrow stacked layout.                                                                          |

**Project tags**

| Tag               | Output                                                   | Validation                                                                                                |
| ----------------- | -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| `hero`            | `<header class="research-hero">`                         | —                                                                                                         |
| `section`         | `<section>`                                              | —                                                                                                         |
| `nav`             | `<nav aria-labelledby>`                                  | `labelledby` required                                                                                     |
| `time`            | `<time datetime>` (inline)                               | `datetime` must match `YYYY-MM-DD`                                                                        |
| `progress`        | `<progress value max aria-label>` (inline, self-closing) | all three attributes required; `value`/`max` are numbers                                                  |
| `terms` / `term`  | `<dl class="research-terms">` with `<dt>`/`<dd>` pairs   | `term.name` required; non-`dt`/`dd` children are dropped                                                  |
| `toggletip`       | `Toggletip.astro` (Popover API)                          | `id` must match `^[a-z][a-z0-9-]*$`; `label` required                                                     |
| `research-cards`  | `ResearchCardGrid.astro`                                 | —                                                                                                         |
| `research-card`   | `ResearchCard.astro`                                     | `title` required. The body must be exactly one block element; otherwise a build error is raised.          |
| `evidence`        | `EvidenceBadge.astro`                                    | `level` ∈ `A B C D`                                                                                       |
| `research-status` | `StatusBadge.astro`                                      | `value` ∈ `Proposed`, `Planned`, `Active`, `Under Investigation`, `Supported`, `Rejected`, `Inconclusive` |

Schemas are **language-independent**. German pages keep the canonical value (for example `value="Proposed"`) and pass a translated `label`.

### 1.5 Content structure

The content is organized into these sections:

```
src/content/docs/{en,de}/
├── index.mdoc                  00 Research dashboard
├── knowledge/                  knowledge map, three domain maps, system landscape, GEO/AI visibility
├── 01-foundation/              overview, research introduction, problem, motivation, objectives, questions, scope,
│                               methodology, approach, literature search protocol, terminology
├── 02-literature/              GEO & AEO, semantics & DOM, rendering & crawling,
│                               structured data, RAG & retrieval, evaluation, HTML processing,
│                               HTML vs. plain text
├── 03-notes/                   paper/technical/architecture notes, ideas, meetings, journal
│   ├── paper-notes/            PAPER-001–003; template/index stays paper-notes.md
│   ├── research-projects/      multi-representation project: eight paired research notes
│   ├── research-journal/       dated entries (YYYY-MM-DD.md)
│   └── templates/              journal entry template
├── 04-hypotheses/              index + seven hypothesis records (.mdoc; legacy routes retained)
├── 05-experiments/             design, test cases/data, environments, metrics, analysis plan,
│                               results, reproducibility and six experiment records (.mdoc)
├── 06-evidence/                key findings, evidence matrix, gaps, contradictions,
│                               limitations, conclusions
├── 07-guidelines/              nine guideline categories
│   └── templates/              guideline record template (.mdoc)
└── 13-reference/               glossary.md: categorized Quick Knowledge reference
```

**Pages and file types**

|                         | Count |
| ----------------------- | ----- |
| Pages per locale        | 90    |
| Total source pages      | 180   |
| Markdown (`.md`) files  | 150   |
| Markdoc (`.mdoc`) files | 30    |

The Markdoc files are 2 dashboards, 14 hypotheses, 12 experiments and 2 templates.

**Glossary / Quick Knowledge**

`13-reference/glossary.md` is one Markdown page per locale containing 100 entries across eight thematic categories. The HTML Semantics & Document Structure category expands the existing Semantic HTML, DOM, and Heading Hierarchy context and adds 47 terms covering document regions, headings, tables, lists, and accessibility. Further entries distinguish DOM complexity, task-defined DOM noise and content-to-noise ratio; product feeds, comparison portals and AI visibility; entity–attribute relationships; and content normalization. English term headings keep term fragments aligned; explanations and field labels are localized. Each entry supplies a German equivalent, definition, explanation, research relevance, related-term links, and sources; its section supplies the category. HTML entries optionally add semantic meaning, accessibility relevance, and code examples. Provider purposes are dated documentation summaries, not empirical findings.

**Research introduction and system landscape**

`01-foundation/introduction.md` gives a bilingual introduction without expanding the dashboard into an essay. It frames the research question, system-dependent access routes, failure points, scope, inference limits and evidence types. `knowledge/system-landscape.md` maps search, AI answer, shopping, comparison, enterprise and acquisition/extraction system categories, possible alternative routes and a non-mandatory processing model. `knowledge/geo-and-ai-visibility.md` treats GEO/AEO as application domains and audits as provider- and method-specific measures. Each page links to research lifecycle records; none claims universal system behavior or a GEO effect.

A separate examples/context section compares eight semantic elements, demonstrates a data table with row/column headers and caption, and distinguishes source HTML, rendered DOM, cleaned HTML, converted text, and retrieval input. It links the existing processing/representation literature, architecture/technical notes, and PAPER-001. WHATWG defines element meanings; W3C WAI/ARIA documents accessibility mappings. Neither source semantics nor accessibility roles establish AI-provider behavior, GEO/AEO gains, or citation effects.

The existing `01-foundation/terminology.md` URL remains available for measurement/evidence definitions and links to the central glossary instead of duplicating technical definitions. Templates, technical notes, and the literature register are linked from the glossary; no empty reference pages or parallel bibliography are introduced. No Markdoc schema, component, dependency, custom navigation, or client script is added.

**HTML processing and content acquisition research**

`02-literature/html-content-processing.md` and `html-vs-plain-text.md` distinguish parsing, cleaning, extraction, representation, chunking, and refinement. Research Notes adds `crawlers-content-acquisition.md`, `ai-search-provider-access.md`, and the first concrete paper appraisal, `paper-notes/htmlrag.md` (`PAPER-001`). The literature register and Paper Notes index link the source appraisal; dashboards and evidence-matrix introductions distinguish it from completed systematic synthesis or project findings.

The paper note records primary-source methods, dataset/metric definitions, selected result cells including counterexamples to universal superiority, limitations, and indirect frontend relevance. The dated provider comparison uses official documentation and marks unresolved internals. No experiment, hypothesis status, evidence classification, finding, or guideline was added or upgraded.

**Research object IDs**

These IDs are identical in both locales:

- Active in preparation: `H-001` and `EXP-001`; the experiment has not been executed.
- Planned: `H-002`–`H-007` and `EXP-002`–`EXP-006`. `H-002` and `EXP-002` concern semantic markup and product–attribute relationships; `EXP-006` is a one-page Swiss Life legacy-versus-modern content-extraction case study (paired EN/DE records; no capture or results).
- Registered literature sources: `PAPER-001` — HtmlRAG, `PAPER-002` — SimpDOM and `PAPER-003` — DOM-LM (same IDs in both locales)
- Formats for new records: `PAPER-###`, `H-###`, `EXP-###`, `FIND-###` and `FE-###`

**Current research relationships.** H-001 is partially addressed by the composite EXP-001; H-002, H-004 and H-005 have scoped tests in EXP-002, EXP-003 and EXP-004. H-003 is deferred: EXP-001 and EXP-005 are related but do not isolate its section-association claim. H-006 is the primary hypothesis for EXP-005; H-007's retrieval prediction is consolidated into H-006 and scored separately from preservation. H-007 remains a Planned, level-D record with its ID and route preserved. EXP-006 is a conditional, descriptive follow-up to EXP-001 and is not an independent replication if source material overlaps. No experiment has produced evidence.

**2026-12-09 ID crosswalk and routes.** H-001 and EXP-001 are unchanged. Former H-002→H-003, H-003→H-004, H-004→H-005, H-005→H-006, H-006→H-007; former EXP-002→EXP-003, EXP-003→EXP-004, EXP-004→EXP-005, EXP-005→EXP-006. Filenames now match current canonical IDs in both locales. Explicit localized frontmatter `slug` values preserve the original numbered routes and their subjects. The new H-002 uses `04-hypotheses/h-002-semantic-html/`; new EXP-002 uses `05-experiments/exp-002-entity-relationships/`. Route numbers are therefore not necessarily canonical IDs or filenames. Historical records use their original numbering; interpret past IDs in their original date's context. Legacy URLs continue to identify the original topics, not the new IDs; no redirect can make an old ID-only URL simultaneously identify both topics.

### 1.6 Components

All components are server-rendered at build time and ship **no JavaScript**.

| Component                | Root element                                                                                 | Props             | Used by               |
| ------------------------ | -------------------------------------------------------------------------------------------- | ----------------- | --------------------- |
| `ResearchCard.astro`     | `<article class="research-card">` containing `<hgroup>` (h3 + lead) or `<h3>`, then the slot | `title`, `lead?`  | `research-card` tag   |
| `ResearchCardGrid.astro` | `<section class="research-card-grid">`                                                       | —                 | `research-cards` tag  |
| `Toggletip.astro`        | `<button popovertarget>` + `<div popover>` with a localized close button                     | `id`, `label`     | `toggletip` tag       |
| `StatusBadge.astro`      | `<span class="research-badge status-…">`                                                     | `value`, `label?` | `research-status` tag |
| `EvidenceBadge.astro`    | `<span class="research-badge evidence-…">`                                                   | `level`, `label?` | `evidence` tag        |

### 1.7 Layouts

The project defines **no custom layouts and no component overrides**. Every page uses Starlight's default page shell:

- `<header>`: site title, search, theme and language selectors
- `<nav>`/`<aside>`: sidebar
- `<main>`: content
- right `<aside>`: table of contents
- `<footer>`: pagination

### 1.8 Styles

CSS is token-driven and ordered with cascade layers:

```css
@layer starlight, research.tokens, research.base, research.components, research.utilities;
```

| File                           | Layer                              | Contents                                                                                                                                                             |
| ------------------------------ | ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `layers.css`                   | —                                  | Declares the layer order above. Starlight's own layers stay lowest.                                                                                                  |
| `custom.css`                   | `research.tokens`, `research.base` | Design tokens (colors, spacing, radius, focus, popover, card sizing; light/dark). Base rules for `:focus-visible`, `caption`, and centred content alongside the TOC. |
| `components/badge.css`         | `research.components`              | Status and evidence badges                                                                                                                                           |
| `components/dashboard.css`     | `research.components`              | Hero panel, section spacing, navigation tiles, definition lists                                                                                                      |
| `components/data-table.css`    | `research.components`              | Container query: tables with labelled cells stack into cards below 32rem                                                                                             |
| `components/research-card.css` | `research.components`              | Grid + subgrid card layout that aligns heading, lead and body across a row                                                                                           |
| `components/toggletip.css`     | `research.components`              | Popover trigger and panel. CSS anchor positioning when supported (`@supports`), with UA centring as the fallback.                                                    |

### 1.9 Scripts

| Package script | Command         | Purpose                                              |
| -------------- | --------------- | ---------------------------------------------------- |
| `dev`          | `astro dev`     | Local dev server with hot reload (default port 4321) |
| `build`        | `astro build`   | Static production build into `dist/`                 |
| `preview`      | `astro preview` | Serves `dist/` locally                               |
| `check`        | `astro check`   | Astro + TypeScript diagnostics                       |

Additional quality scripts:

| Script                    | Purpose                                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------------- |
| `lint` / `lint:fix`       | Biome lint, import organization and formatting for JS/TS, JSON and CSS; optional safe fixes |
| `format:check` / `format` | Prettier check/write for Astro, Markdown/Markdoc and YAML                                   |
| `lint:staged`             | Run lint-staged on staged files, using the formatter assigned to each extension             |
| `validate`                | Run lint, formatting check, Astro/TypeScript diagnostics and production build               |
| `prepare`                 | Install Husky hooks after dependency installation                                           |

`biome.json` limits Biome to JS/TS, JSON and CSS. `.prettierrc.json` loads `prettier-plugin-astro`; `.mdoc` uses the Markdown parser with embedded-language formatting disabled. `.prettierignore` excludes generated files, local notes, the pnpm lockfile and the vendored Google skill. Biome does not replace TypeScript checking: `astro check` remains authoritative for types and Astro components. Two targeted Biome suppressions preserve the intentional CSS subgrid fallback declarations.

Husky runs lint-staged in `pre-commit`, commitlint in `commit-msg`, and `pnpm run validate` in `pre-push`. `commitlint.config.mjs` extends the conventional configuration. New messages follow `type(scope): description`; historical messages are not rewritten. These are local hooks, not server-side enforcement; CI and branch protection are not configured. There is no permanent test or link-check script.

**Lightweight trunk-based workflow:** `main` is the primary and normally active branch. Small research notes, literature/reference updates, hypothesis refinements, findings, evidence assessments, guidelines and translations may be committed directly, preserving paired content and research IDs. Short-lived `feature/...`, `experiment/...`, `refactor/...` or `fix/...` branches and PRs targeting `main` are used when larger technical work, architectural changes, components/navigation, substantial refactoring or experiments benefit from review or isolation. No permanent `develop`/`release` branches or blanket PR requirement are introduced.

The existing hooks apply equally to direct commits and temporary branches. Synchronize clean work with `git pull --ff-only origin main`, stage relevant files explicitly, fix validation failures and never force-push shared `main`. Delete temporary branches after merging. See README for the authoring commands and Conventional Commit examples. This is a documented workflow, not an additional branch-checking hook.

Repository inspection on 2026-11-04 found only local/remote `main`, GitHub's default branch set to `main`, no classic branch protection, no effective rules for `main`, and no GitHub Actions workflow. These remote settings were inspected read-only and were not changed. CI remains an optional future safety net, not an implemented or required PR gate.

### 1.10 Dependencies

| Package                           | Version         | Kind          | Role                                        |
| --------------------------------- | --------------- | ------------- | ------------------------------------------- |
| `astro`                           | 7.4.14 (pinned) | runtime/build | Framework and static build                  |
| `@astrojs/starlight`              | 0.43.2 (pinned) | build         | Documentation framework                     |
| `@astrojs/markdoc`                | 2.1.6 (pinned)  | build         | Markdoc content support                     |
| `@astrojs/starlight-markdoc`      | 0.7.0 (pinned)  | build         | Starlight Markdoc preset (`extends`)        |
| `@astrojs/check`                  | 0.9.12          | dev           | `astro check`                               |
| `typescript`                      | 6.0.3           | dev           | Type checking; newest supported major       |
| `@biomejs/biome`                  | 2.6.4           | dev           | JS/TS, JSON and CSS lint/format             |
| `prettier`                        | 3.9.10          | dev           | Astro, Markdown/Markdoc and YAML formatting |
| `prettier-plugin-astro`           | 1.1.2           | dev           | Astro parser/formatter                      |
| `husky`                           | 9.1.7           | dev           | Git hook installation                       |
| `lint-staged`                     | 17.6.0          | dev           | Staged-file checks                          |
| `@commitlint/cli`                 | 21.2.4          | dev           | Commit message validation                   |
| `@commitlint/config-conventional` | 21.2.4          | dev           | Conventional Commits rules                  |

Important transitive packages (not declared directly) include:

- `@astrojs/sitemap` 3.7.4
- `pagefind` 1.6.0
- `astro-expressive-code` 0.44.3

### 1.11 Build and deployment configuration

- The build target is static HTML (`dist/`).
- There is **no deployment configuration**: no CI workflow, host config, adapter, Dockerfile, or `_redirects`/`vercel.json`/`netlify.toml`.
- `SITE_URL` is the only build-time environment variable.
- pnpm is the sole package manager, pinned to `11.25.0` in `package.json`. `pnpm-lock.yaml` is the only dependency lockfile.

---

## 2. Architecture overview

### 2.1 How it works

1. **Content authoring.** Researchers write `.md` (free-form) or `.mdoc` (structured, validated) files under `src/content/docs/{en,de}/`. Frontmatter supplies `title`, `description` and optional sidebar data. UI strings live in `src/content/i18n/*.json`.
2. **Content processing.** Starlight's `docsLoader()` reads all files into the `docs` content collection and validates frontmatter with `docsSchema()`. `i18nLoader()` loads UI strings, validated by `i18nSchema()` extended with `research.popover.close`.
3. **Markdoc rendering.** `.mdoc` files are parsed into an AST and validated against `markdoc.config.mjs`. Unknown tags, invalid attribute values or a malformed `research-card` **fail the build**. Valid nodes are transformed into HTML elements or Astro components.
4. **Astro build.** Astro renders each collection entry inside Starlight's page layout, bundles and minifies CSS/JS into hashed files in `dist/_astro/`, then runs post-build integrations:
   - **Pagefind** creates the search index.
   - **Sitemap** runs only when `site` is set.
5. **Routing.** Routes are file-based. `src/content/docs/en/02-literature/geo-aeo.md` becomes `/en/02-literature/geo-aeo/`, and `index.*` maps to its directory. Starlight's language selector links to the same relative path in the other locale; a missing translation falls back to the English content with a notice.
6. **Static generation.** 141 HTML pages are built:
   - 70 EN pages
   - 70 DE pages
   - the 404 page

   The root `/` redirect page is generated as well.

7. **Asset handling.** `public/` files are copied as-is. CSS from `customCss` is merged with Starlight's CSS into a hashed `common.*.css`. Component styles are layered, so no specificity overrides are needed.
8. **Output.** `dist/` (≈ 7.4 MB, of which ≈ 1.3 MB is the Pagefind index) contains HTML, `_astro/` assets, `pagefind/`, `favicon.svg` and, with `SITE_URL` set, `sitemap-index.xml` and `sitemap-0.xml`.
9. **Hosting assumptions.** Any static host or CDN that serves files works (GitHub Pages, Netlify, Cloudflare Pages, S3 + CDN, nginx). No server runtime, environment secrets or database are required.

### 2.2 Where code runs

| Layer                    | What happens there                                                                                                                                                                                                                                               |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Build time (Node.js)** | Content loading and schema validation; Markdoc parsing, validation and transforms; Astro component rendering to HTML; i18n string resolution; CSS bundling; Pagefind indexing; sitemap/canonical/`hreflang` generation (only with `SITE_URL`).                   |
| **Browser**              | Static HTML + CSS. Small Starlight scripts: search dialog and Pagefind client, TOC highlighting, mobile TOC, theme and language selectors. The status-legend toggletip uses the **native Popover API with no JavaScript**. Project components add no JavaScript. |
| **Server**               | **None.** In production the site is plain files. `astro dev`/`astro preview` are local development servers only, not part of the deployed architecture.                                                                                                          |

### 2.3 Diagram — build and delivery pipeline

```mermaid
flowchart LR
  subgraph Sources["Content sources (Git)"]
    MD["Markdown .md<br/>notes, pages"]
    MDOC[".mdoc Markdoc<br/>dashboard, hypotheses, experiments"]
    I18N["i18n JSON<br/>en.json / de.json"]
    PUB["public/<br/>favicon.svg"]
  end

  subgraph Build["Build time — Node.js (astro build)"]
    CFG["astro.config.mjs<br/>locales, sidebar, customCss, redirect"]
    LOADER["Starlight docsLoader + i18nLoader<br/>schema validation"]
    MDC["Markdoc engine<br/>markdoc.config.mjs:<br/>tags, nodes, validation"]
    COMP["Astro components<br/>ResearchCard, Grid, Toggletip,<br/>Status/Evidence badges"]
    SL["Starlight layout<br/>header, sidebar, TOC, footer"]
    CSS["Layered CSS<br/>tokens → base → components"]
    POST["Post-build:<br/>Pagefind index, sitemap*"]
  end

  subgraph Output["dist/ (static files)"]
    HTML["HTML /en/… /de/…"]
    ASSETS["_astro/ CSS + JS"]
    IDX["pagefind/ index"]
    SM["sitemap*.xml"]
  end

  HOST["Static host / CDN<br/>(not configured)"]
  BROWSER["Browser<br/>HTML + CSS, Popover API,<br/>Starlight search/TOC scripts"]

  MD --> LOADER
  MDOC --> LOADER
  I18N --> LOADER
  CFG --> SL
  LOADER --> MDC --> COMP --> SL
  LOADER --> SL
  CSS --> SL
  SL --> HTML
  SL --> ASSETS
  HTML --> POST
  POST --> IDX
  POST --> SM
  PUB --> Output
  Output --> HOST --> BROWSER
```

\* The sitemap is generated only when `SITE_URL` is set.

### 2.4 Diagram — directory and component relationships

```mermaid
flowchart TB
  CFG["astro.config.mjs"] -->|customCss| STY
  CFG -->|integrations| MDCFG["markdoc.config.mjs"]
  CFG -->|sidebar slugs and autogenerate| DOCS
  CC["src/content.config.ts"] -->|docs + i18n collections| DOCS
  CC --> I18N["src/content/i18n/en.json, de.json"]

  subgraph DOCS["src/content/docs"]
    EN["en/ (70 pages)"]
    DE["de/ (70 pages, same paths)"]
    DASH["{en,de}/index.mdoc<br/>dashboard"]
    REC["04-hypotheses/*.mdoc<br/>05-experiments/*.mdoc"]
  end

  MDCFG -->|tag: research-cards| GRID["ResearchCardGrid.astro"]
  MDCFG -->|tag: research-card| CARD["ResearchCard.astro"]
  MDCFG -->|tag: toggletip| TT["Toggletip.astro"]
  MDCFG -->|tag: research-status| SB["StatusBadge.astro"]
  MDCFG -->|tag: evidence| EB["EvidenceBadge.astro"]
  MDCFG -->|tags: hero, section, nav, time,<br/>progress, terms, term; table node| HTMLEL["Native HTML elements"]

  DASH --> GRID & CARD & TT & SB & HTMLEL
  REC --> SB & EB
  TT -->|"t('research.popover.close')"| I18N

  subgraph STY["src/styles"]
    L["layers.css"] --> T["custom.css<br/>tokens + base"]
    T --> C1["components/research-card.css"]
    T --> C2["components/dashboard.css"]
    T --> C3["components/data-table.css"]
    T --> C4["components/toggletip.css"]
    T --> C5["components/badge.css"]
  end

  C1 -.styles.-> CARD & GRID
  C4 -.styles.-> TT
  C5 -.styles.-> SB & EB
```

---

## 3. Routes and sitemap

### 3.1 Special routes

| Route         | Source                            | Notes                                                     |
| ------------- | --------------------------------- | --------------------------------------------------------- |
| `/`           | `redirects` in `astro.config.mjs` | Static meta-refresh page to `/en/` with `robots: noindex` |
| `/404.html`   | `src/pages/404.astro`             | Custom static 404 using Starlight's layout                |
| `/pagefind/*` | Pagefind                          | Search index and client                                   |

### 3.2 Sitemap and localization metadata

- **Enabled:** Starlight automatically adds `@astrojs/sitemap` when Astro's `site` option is set. No separate sitemap package is installed or needed.
- **Default build (no `SITE_URL`):** the build logs `The Sitemap integration requires the site astro.config option. Skipping.` and produces no sitemap. Pages contain **no** `<link rel="canonical">` and **no** `hreflang` alternates.
- **Historically verified before the glossary addition, with a placeholder origin** (`SITE_URL=https://research.example.org pnpm run build`, used for testing only):
  - `sitemap-index.xml` and `sitemap-0.xml` are generated, with 128 `<loc>` entries (all EN and DE pages; no 404, no redirect).
  - The sitemap has 256 `xhtml:link` language alternates.
  - Every page has a self-referencing canonical plus `hreflang="en"`, `hreflang="de"` and `hreflang="x-default"` (pointing to English).
  - `<html lang>` is `en` or `de` per locale.
- **Limitation:** **no production domain is configured.** None is invented here. Set `SITE_URL` to the real origin in the deployment build to enable the sitemap, canonical and `hreflang` output.

### 3.3 Route inventory

The inventory below lists all 180 current documentation routes (90 per locale). This includes the bilingual research introduction and the two new Knowledge topics, in addition to the research-project and descriptive research-record routes. Every locale route has a paired relative source path.

The multi-representation project adds `/en/03-notes/research-projects/multi-representation/` and its `/de/` counterpart, plus these seven paired child routes: `technical-background/`, `ai-provider-content-access/`, `aem-implementation/`, `experiment-design/`, `hypotheses-and-evidence/`, `architecture-recommendations/`, and `sources/`. Their source files are the corresponding `index.md` and `.md` files under each locale's `03-notes/research-projects/multi-representation/` directory.

**Content types**

| Source content type        | Count |
| -------------------------- | ----- |
| Markdown (`.md`)           | 150   |
| Markdoc (`.mdoc`)          | 30    |
| Hypothesis records (7 × 2) | 14    |
| Experiment records (6 × 2) | 12    |
| Dashboards (1 × 2)         | 2     |
| Markdoc templates (1 × 2)  | 2     |
| Markdown templates (1 × 2) | 2     |

| Route                                                                               | Language | Page title                                                    | Source file                                                                                           | Content type                |
| ----------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | --------------------------- |
| `/en/01-foundation/approach/`                                                       | en       | Research Approach                                             | `src/content/docs/en/01-foundation/approach.md`                                                       | Markdown page               |
| `/en/01-foundation/`                                                                | en       | Research Overview                                             | `src/content/docs/en/01-foundation/index.md`                                                          | Section overview (Markdown) |
| `/en/01-foundation/introduction/`                                                   | en       | Research Introduction                                         | `src/content/docs/en/01-foundation/introduction.md`                                                   | Markdown page               |
| `/en/01-foundation/literature-search/`                                              | en       | Literature Search Protocol                                    | `src/content/docs/en/01-foundation/literature-search.md`                                              | Markdown page               |
| `/en/01-foundation/methodology/`                                                    | en       | Research Methodology                                          | `src/content/docs/en/01-foundation/methodology.md`                                                    | Markdown page               |
| `/en/01-foundation/motivation/`                                                     | en       | Motivation                                                    | `src/content/docs/en/01-foundation/motivation.md`                                                     | Markdown page               |
| `/en/01-foundation/objectives/`                                                     | en       | Research Objectives                                           | `src/content/docs/en/01-foundation/objectives.md`                                                     | Markdown page               |
| `/en/01-foundation/problem-statement/`                                              | en       | Problem Statement                                             | `src/content/docs/en/01-foundation/problem-statement.md`                                              | Markdown page               |
| `/en/01-foundation/questions/`                                                      | en       | Research Questions                                            | `src/content/docs/en/01-foundation/questions.md`                                                      | Markdown page               |
| `/en/01-foundation/scope/`                                                          | en       | Scope & Limitations                                           | `src/content/docs/en/01-foundation/scope.md`                                                          | Markdown page               |
| `/en/01-foundation/terminology/`                                                    | en       | Terminology & Definitions                                     | `src/content/docs/en/01-foundation/terminology.md`                                                    | Markdown page               |
| `/en/02-literature/evaluation/`                                                     | en       | Evaluation                                                    | `src/content/docs/en/02-literature/evaluation.md`                                                     | Markdown page               |
| `/en/02-literature/geo-aeo/`                                                        | en       | GEO & AEO                                                     | `src/content/docs/en/02-literature/geo-aeo.md`                                                        | Markdown page               |
| `/en/02-literature/html-content-processing/`                                        | en       | HTML Content Processing                                       | `src/content/docs/en/02-literature/html-content-processing.md`                                        | Markdown page               |
| `/en/02-literature/html-vs-plain-text/`                                             | en       | HTML vs. Plain Text                                           | `src/content/docs/en/02-literature/html-vs-plain-text.md`                                             | Markdown page               |
| `/en/02-literature/`                                                                | en       | Literature Review                                             | `src/content/docs/en/02-literature/index.md`                                                          | Section overview (Markdown) |
| `/en/02-literature/rag-retrieval/`                                                  | en       | RAG & Information Retrieval                                   | `src/content/docs/en/02-literature/rag-retrieval.md`                                                  | Markdown page               |
| `/en/02-literature/rendering-crawling/`                                             | en       | Rendering & Crawling                                          | `src/content/docs/en/02-literature/rendering-crawling.md`                                             | Markdown page               |
| `/en/02-literature/semantics-dom/`                                                  | en       | Semantic HTML & DOM                                           | `src/content/docs/en/02-literature/semantics-dom.md`                                                  | Markdown page               |
| `/en/02-literature/structured-data/`                                                | en       | Structured Data & Entities                                    | `src/content/docs/en/02-literature/structured-data.md`                                                | Markdown page               |
| `/en/03-notes/architecture-observations/`                                           | en       | Architecture Observations                                     | `src/content/docs/en/03-notes/architecture-observations.md`                                           | Markdown page               |
| `/en/03-notes/ai-search-provider-access/`                                           | en       | AI Search Provider Access                                     | `src/content/docs/en/03-notes/ai-search-provider-access.md`                                           | Markdown page               |
| `/en/03-notes/crawlers-content-acquisition/`                                        | en       | Crawlers & Content Acquisition                                | `src/content/docs/en/03-notes/crawlers-content-acquisition.md`                                        | Markdown page               |
| `/en/03-notes/ideas-questions/`                                                     | en       | Ideas & Questions                                             | `src/content/docs/en/03-notes/ideas-questions.md`                                                     | Markdown page               |
| `/en/03-notes/`                                                                     | en       | Research Notes                                                | `src/content/docs/en/03-notes/index.md`                                                               | Section overview (Markdown) |
| `/en/03-notes/meeting-notes/`                                                       | en       | Meeting Notes                                                 | `src/content/docs/en/03-notes/meeting-notes.md`                                                       | Markdown page               |
| `/en/03-notes/paper-notes/`                                                         | en       | Paper Notes                                                   | `src/content/docs/en/03-notes/paper-notes.md`                                                         | Markdown page               |
| `/en/03-notes/paper-notes/htmlrag/`                                                 | en       | PAPER-001 — HtmlRAG                                           | `src/content/docs/en/03-notes/paper-notes/htmlrag.md`                                                 | Markdown page               |
| `/en/03-notes/paper-notes/simpdom/`                                                 | en       | PAPER-002 — SimpDOM                                           | `src/content/docs/en/03-notes/paper-notes/simpdom.md`                                                 | Markdown page               |
| `/en/03-notes/paper-notes/dom-lm/`                                                  | en       | PAPER-003 — DOM-LM                                            | `src/content/docs/en/03-notes/paper-notes/dom-lm.md`                                                  | Markdown page               |
| `/en/03-notes/research-journal/`                                                    | en       | Research Journal                                              | `src/content/docs/en/03-notes/research-journal.md`                                                    | Markdown page               |
| `/en/03-notes/research-journal/2026-11-04/`                                         | en       | 2026-11-04 — Workspace setup and initial framing              | `src/content/docs/en/03-notes/research-journal/2026-11-04.md`                                         | Journal entry (Markdown)    |
| `/en/03-notes/research-projects/multi-representation/`                              | en       | Multi-representation content architecture                     | `src/content/docs/en/03-notes/research-projects/multi-representation/index.md`                        | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/aem-implementation/`           | en       | AEM as a Cloud Service implementation                         | `src/content/docs/en/03-notes/research-projects/multi-representation/aem-implementation.md`           | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/ai-provider-content-access/`   | en       | AI provider content access                                    | `src/content/docs/en/03-notes/research-projects/multi-representation/ai-provider-content-access.md`   | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/architecture-recommendations/` | en       | Multi-representation architecture recommendations             | `src/content/docs/en/03-notes/research-projects/multi-representation/architecture-recommendations.md` | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/experiment-design/`            | en       | Multi-representation experiment design                        | `src/content/docs/en/03-notes/research-projects/multi-representation/experiment-design.md`            | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/hypotheses-and-evidence/`      | en       | Multi-representation hypotheses and evidence                  | `src/content/docs/en/03-notes/research-projects/multi-representation/hypotheses-and-evidence.md`      | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/sources/`                      | en       | Multi-representation annotated sources                        | `src/content/docs/en/03-notes/research-projects/multi-representation/sources.md`                      | Markdown page               |
| `/en/03-notes/research-projects/multi-representation/technical-background/`         | en       | Multi-representation technical background                     | `src/content/docs/en/03-notes/research-projects/multi-representation/technical-background.md`         | Markdown page               |
| `/en/03-notes/technical-notes/`                                                     | en       | Technical Notes                                               | `src/content/docs/en/03-notes/technical-notes.md`                                                     | Markdown page               |
| `/en/03-notes/templates/journal-entry/`                                             | en       | Research Journal Entry Template                               | `src/content/docs/en/03-notes/templates/journal-entry.md`                                             | Template (Markdown)         |
| `/en/04-hypotheses/h-001/`                                                          | en       | H-001 — HTML Architecture and AI Content Processing           | `src/content/docs/en/04-hypotheses/h-001.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/en/04-hypotheses/h-002/`                                                          | en       | H-003 — DOM Hierarchy and Content Extraction                  | `src/content/docs/en/04-hypotheses/h-003.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/en/04-hypotheses/h-003/`                                                          | en       | H-004 — Rendering Strategy                                    | `src/content/docs/en/04-hypotheses/h-004.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/en/04-hypotheses/h-004/`                                                          | en       | H-005 — JSON-LD and Visible HTML                              | `src/content/docs/en/04-hypotheses/h-005.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/en/04-hypotheses/h-005/`                                                          | en       | H-006 — Content Architecture and RAG Chunking                 | `src/content/docs/en/04-hypotheses/h-006.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/en/04-hypotheses/h-006/`                                                          | en       | H-007 — Document Structure and Retrieval Quality              | `src/content/docs/en/04-hypotheses/h-007.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/en/04-hypotheses/`                                                                | en       | Hypotheses                                                    | `src/content/docs/en/04-hypotheses/index.md`                                                          | Section overview (Markdown) |
| `/en/05-experiments/analysis-plan/`                                                 | en       | Experiment Analysis Plan                                      | `src/content/docs/en/05-experiments/analysis-plan.md`                                                 | Markdown page               |
| `/en/05-experiments/design/`                                                        | en       | Experimental Design                                           | `src/content/docs/en/05-experiments/design.md`                                                        | Markdown page               |
| `/en/05-experiments/environments/`                                                  | en       | Test Environments                                             | `src/content/docs/en/05-experiments/environments.md`                                                  | Markdown page               |
| `/en/05-experiments/exp-001/`                                                       | en       | EXP-001 — Legacy vs. Modern HTML Architecture                 | `src/content/docs/en/05-experiments/exp-001.mdoc`                                                     | Experiment record (Markdoc) |
| `/en/05-experiments/exp-002/`                                                       | en       | EXP-003 — Rendering Strategy                                  | `src/content/docs/en/05-experiments/exp-003.mdoc`                                                     | Experiment record (Markdoc) |
| `/en/05-experiments/exp-003/`                                                       | en       | EXP-004 — Structured Data                                     | `src/content/docs/en/05-experiments/exp-004.mdoc`                                                     | Experiment record (Markdoc) |
| `/en/05-experiments/exp-004/`                                                       | en       | EXP-005 — Content Architecture                                | `src/content/docs/en/05-experiments/exp-005.mdoc`                                                     | Experiment record (Markdoc) |
| `/en/05-experiments/exp-005/`                                                       | en       | EXP-006 — Content Extraction Case Study                       | `src/content/docs/en/05-experiments/exp-006.mdoc`                                                     | Experiment record (Markdoc) |
| `/en/05-experiments/`                                                               | en       | Experiments                                                   | `src/content/docs/en/05-experiments/index.md`                                                         | Section overview (Markdown) |
| `/en/05-experiments/metrics/`                                                       | en       | Metrics & Evaluation                                          | `src/content/docs/en/05-experiments/metrics.md`                                                       | Markdown page               |
| `/en/05-experiments/reproducibility/`                                               | en       | Reproducibility                                               | `src/content/docs/en/05-experiments/reproducibility.md`                                               | Markdown page               |
| `/en/05-experiments/results/`                                                       | en       | Experiment Results                                            | `src/content/docs/en/05-experiments/results.md`                                                       | Markdown page               |
| `/en/05-experiments/test-cases-data/`                                               | en       | Test Cases & Test Data                                        | `src/content/docs/en/05-experiments/test-cases-data.md`                                               | Markdown page               |
| `/en/06-evidence/conclusions/`                                                      | en       | Conclusions                                                   | `src/content/docs/en/06-evidence/conclusions.md`                                                      | Markdown page               |
| `/en/06-evidence/contradictions/`                                                   | en       | Contradictory Evidence                                        | `src/content/docs/en/06-evidence/contradictions.md`                                                   | Markdown page               |
| `/en/06-evidence/gaps/`                                                             | en       | Research Gaps                                                 | `src/content/docs/en/06-evidence/gaps.md`                                                             | Markdown page               |
| `/en/06-evidence/`                                                                  | en       | Findings & Evidence                                           | `src/content/docs/en/06-evidence/index.md`                                                            | Section overview (Markdown) |
| `/en/06-evidence/key-findings/`                                                     | en       | Key Findings                                                  | `src/content/docs/en/06-evidence/key-findings.md`                                                     | Markdown page               |
| `/en/06-evidence/limitations/`                                                      | en       | Limitations                                                   | `src/content/docs/en/06-evidence/limitations.md`                                                      | Markdown page               |
| `/en/06-evidence/matrix/`                                                           | en       | Evidence Matrix                                               | `src/content/docs/en/06-evidence/matrix.md`                                                           | Markdown page               |
| `/en/07-guidelines/accessibility/`                                                  | en       | Accessibility                                                 | `src/content/docs/en/07-guidelines/accessibility.md`                                                  | Markdown page               |
| `/en/07-guidelines/content-architecture/`                                           | en       | Content Architecture                                          | `src/content/docs/en/07-guidelines/content-architecture.md`                                           | Markdown page               |
| `/en/07-guidelines/entities/`                                                       | en       | Entity Architecture                                           | `src/content/docs/en/07-guidelines/entities.md`                                                       | Markdown page               |
| `/en/07-guidelines/extractability/`                                                 | en       | AI Readability & Extractability                               | `src/content/docs/en/07-guidelines/extractability.md`                                                 | Markdown page               |
| `/en/07-guidelines/`                                                                | en       | Frontend Architecture Guidelines                              | `src/content/docs/en/07-guidelines/index.md`                                                          | Section overview (Markdown) |
| `/en/07-guidelines/performance/`                                                    | en       | Performance & Technical Quality                               | `src/content/docs/en/07-guidelines/performance.md`                                                    | Markdown page               |
| `/en/07-guidelines/rendering/`                                                      | en       | Rendering & Crawlability                                      | `src/content/docs/en/07-guidelines/rendering.md`                                                      | Markdown page               |
| `/en/07-guidelines/semantics-dom/`                                                  | en       | Semantic HTML & DOM                                           | `src/content/docs/en/07-guidelines/semantics-dom.md`                                                  | Markdown page               |
| `/en/07-guidelines/structured-data/`                                                | en       | Structured Data                                               | `src/content/docs/en/07-guidelines/structured-data.md`                                                | Markdown page               |
| `/en/07-guidelines/templates/guideline/`                                            | en       | Guideline Record Template                                     | `src/content/docs/en/07-guidelines/templates/guideline.mdoc`                                          | Template (Markdoc)          |
| `/en/07-guidelines/validation/`                                                     | en       | Validation & Testing                                          | `src/content/docs/en/07-guidelines/validation.md`                                                     | Markdown page               |
| `/en/13-reference/glossary/`                                                        | en       | Glossary / Quick Knowledge                                    | `src/content/docs/en/13-reference/glossary.md`                                                        | Markdown page               |
| `/en/knowledge/`                                                                    | en       | Knowledge map                                                 | `src/content/docs/en/knowledge/index.md`                                                              | Section overview (Markdown) |
| `/en/knowledge/ai-systems/`                                                         | en       | AI search & information systems                               | `src/content/docs/en/knowledge/ai-systems.md`                                                         | Markdown page               |
| `/en/knowledge/geo-and-ai-visibility/`                                              | en       | GEO & AI Visibility                                           | `src/content/docs/en/knowledge/geo-and-ai-visibility.md`                                              | Markdown page               |
| `/en/knowledge/website-architecture/`                                               | en       | Website & content architecture                                | `src/content/docs/en/knowledge/website-architecture.md`                                               | Markdown page               |
| `/en/knowledge/processing-and-evaluation/`                                          | en       | Acquisition, processing & evaluation                          | `src/content/docs/en/knowledge/processing-and-evaluation.md`                                          | Markdown page               |
| `/en/knowledge/system-landscape/`                                                   | en       | External Information-System Landscape                         | `src/content/docs/en/knowledge/system-landscape.md`                                                   | Markdown page               |
| `/en/`                                                                              | en       | Frontend Architecture for AI                                  | `src/content/docs/en/index.mdoc`                                                                      | Dashboard (Markdoc)         |
| `/de/01-foundation/approach/`                                                       | de       | Forschungsansatz                                              | `src/content/docs/de/01-foundation/approach.md`                                                       | Markdown page               |
| `/de/01-foundation/`                                                                | de       | Forschungsüberblick                                           | `src/content/docs/de/01-foundation/index.md`                                                          | Section overview (Markdown) |
| `/de/01-foundation/introduction/`                                                   | de       | Forschungseinführung                                          | `src/content/docs/de/01-foundation/introduction.md`                                                   | Markdown page               |
| `/de/01-foundation/literature-search/`                                              | de       | Suchprotokoll für die Literaturrecherche                      | `src/content/docs/de/01-foundation/literature-search.md`                                              | Markdown page               |
| `/de/01-foundation/methodology/`                                                    | de       | Forschungsmethodik                                            | `src/content/docs/de/01-foundation/methodology.md`                                                    | Markdown page               |
| `/de/01-foundation/motivation/`                                                     | de       | Motivation                                                    | `src/content/docs/de/01-foundation/motivation.md`                                                     | Markdown page               |
| `/de/01-foundation/objectives/`                                                     | de       | Forschungsziele                                               | `src/content/docs/de/01-foundation/objectives.md`                                                     | Markdown page               |
| `/de/01-foundation/problem-statement/`                                              | de       | Problemstellung                                               | `src/content/docs/de/01-foundation/problem-statement.md`                                              | Markdown page               |
| `/de/01-foundation/questions/`                                                      | de       | Forschungsfragen                                              | `src/content/docs/de/01-foundation/questions.md`                                                      | Markdown page               |
| `/de/01-foundation/scope/`                                                          | de       | Umfang und Einschränkungen                                    | `src/content/docs/de/01-foundation/scope.md`                                                          | Markdown page               |
| `/de/01-foundation/terminology/`                                                    | de       | Terminologie und Definitionen                                 | `src/content/docs/de/01-foundation/terminology.md`                                                    | Markdown page               |
| `/de/02-literature/evaluation/`                                                     | de       | Evaluation                                                    | `src/content/docs/de/02-literature/evaluation.md`                                                     | Markdown page               |
| `/de/02-literature/geo-aeo/`                                                        | de       | GEO und AEO                                                   | `src/content/docs/de/02-literature/geo-aeo.md`                                                        | Markdown page               |
| `/de/02-literature/html-content-processing/`                                        | de       | HTML-Inhaltsverarbeitung                                      | `src/content/docs/de/02-literature/html-content-processing.md`                                        | Markdown page               |
| `/de/02-literature/html-vs-plain-text/`                                             | de       | HTML vs. Plain Text                                           | `src/content/docs/de/02-literature/html-vs-plain-text.md`                                             | Markdown page               |
| `/de/02-literature/`                                                                | de       | Literaturrecherche                                            | `src/content/docs/de/02-literature/index.md`                                                          | Section overview (Markdown) |
| `/de/02-literature/rag-retrieval/`                                                  | de       | RAG und Information Retrieval                                 | `src/content/docs/de/02-literature/rag-retrieval.md`                                                  | Markdown page               |
| `/de/02-literature/rendering-crawling/`                                             | de       | Rendering und Crawling                                        | `src/content/docs/de/02-literature/rendering-crawling.md`                                             | Markdown page               |
| `/de/02-literature/semantics-dom/`                                                  | de       | Semantisches HTML und DOM                                     | `src/content/docs/de/02-literature/semantics-dom.md`                                                  | Markdown page               |
| `/de/02-literature/structured-data/`                                                | de       | Strukturierte Daten und Entitäten                             | `src/content/docs/de/02-literature/structured-data.md`                                                | Markdown page               |
| `/de/03-notes/architecture-observations/`                                           | de       | Architekturbeobachtungen                                      | `src/content/docs/de/03-notes/architecture-observations.md`                                           | Markdown page               |
| `/de/03-notes/ai-search-provider-access/`                                           | de       | Inhaltszugriff von KI-Suchanbietern                           | `src/content/docs/de/03-notes/ai-search-provider-access.md`                                           | Markdown page               |
| `/de/03-notes/crawlers-content-acquisition/`                                        | de       | Crawler und Inhaltsbeschaffung                                | `src/content/docs/de/03-notes/crawlers-content-acquisition.md`                                        | Markdown page               |
| `/de/03-notes/ideas-questions/`                                                     | de       | Ideen und Fragen                                              | `src/content/docs/de/03-notes/ideas-questions.md`                                                     | Markdown page               |
| `/de/03-notes/`                                                                     | de       | Forschungsnotizen                                             | `src/content/docs/de/03-notes/index.md`                                                               | Section overview (Markdown) |
| `/de/03-notes/meeting-notes/`                                                       | de       | Besprechungsnotizen                                           | `src/content/docs/de/03-notes/meeting-notes.md`                                                       | Markdown page               |
| `/de/03-notes/paper-notes/`                                                         | de       | Paper-Notizen                                                 | `src/content/docs/de/03-notes/paper-notes.md`                                                         | Markdown page               |
| `/de/03-notes/paper-notes/htmlrag/`                                                 | de       | PAPER-001 — HtmlRAG                                           | `src/content/docs/de/03-notes/paper-notes/htmlrag.md`                                                 | Markdown page               |
| `/de/03-notes/paper-notes/simpdom/`                                                 | de       | PAPER-002 — SimpDOM                                           | `src/content/docs/de/03-notes/paper-notes/simpdom.md`                                                 | Markdown page               |
| `/de/03-notes/paper-notes/dom-lm/`                                                  | de       | PAPER-003 — DOM-LM                                            | `src/content/docs/de/03-notes/paper-notes/dom-lm.md`                                                  | Markdown page               |
| `/de/03-notes/research-journal/`                                                    | de       | Forschungstagebuch                                            | `src/content/docs/de/03-notes/research-journal.md`                                                    | Markdown page               |
| `/de/03-notes/research-journal/2026-11-04/`                                         | de       | 2026-11-04 — Einrichtung und erster Forschungsrahmen          | `src/content/docs/de/03-notes/research-journal/2026-11-04.md`                                         | Journal entry (Markdown)    |
| `/de/03-notes/research-projects/multi-representation/`                              | de       | Inhaltsarchitektur mit mehreren Repräsentationen              | `src/content/docs/de/03-notes/research-projects/multi-representation/index.md`                        | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/aem-implementation/`           | de       | Implementierung mit AEM as a Cloud Service                    | `src/content/docs/de/03-notes/research-projects/multi-representation/aem-implementation.md`           | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/ai-provider-content-access/`   | de       | Inhaltszugriff von KI-Anbietern                               | `src/content/docs/de/03-notes/research-projects/multi-representation/ai-provider-content-access.md`   | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/architecture-recommendations/` | de       | Architekturempfehlungen zur Mehrfachrepräsentation            | `src/content/docs/de/03-notes/research-projects/multi-representation/architecture-recommendations.md` | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/experiment-design/`            | de       | Experimententwurf zur Mehrfachrepräsentation                  | `src/content/docs/de/03-notes/research-projects/multi-representation/experiment-design.md`            | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/hypotheses-and-evidence/`      | de       | Hypothesen und Evidenz zur Mehrfachrepräsentation             | `src/content/docs/de/03-notes/research-projects/multi-representation/hypotheses-and-evidence.md`      | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/sources/`                      | de       | Kommentierte Quellen zur Mehrfachrepräsentation               | `src/content/docs/de/03-notes/research-projects/multi-representation/sources.md`                      | Markdown page               |
| `/de/03-notes/research-projects/multi-representation/technical-background/`         | de       | Technischer Hintergrund der Mehrfachrepräsentation            | `src/content/docs/de/03-notes/research-projects/multi-representation/technical-background.md`         | Markdown page               |
| `/de/03-notes/technical-notes/`                                                     | de       | Technische Notizen                                            | `src/content/docs/de/03-notes/technical-notes.md`                                                     | Markdown page               |
| `/de/03-notes/templates/journal-entry/`                                             | de       | Vorlage für Tagebucheinträge                                  | `src/content/docs/de/03-notes/templates/journal-entry.md`                                             | Template (Markdown)         |
| `/de/04-hypotheses/h-001/`                                                          | de       | H-001 — HTML-Architektur und KI-gestützte Inhaltsverarbeitung | `src/content/docs/de/04-hypotheses/h-001.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/de/04-hypotheses/h-002/`                                                          | de       | H-003 — DOM-Hierarchie und Inhaltsextraktion                  | `src/content/docs/de/04-hypotheses/h-003.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/de/04-hypotheses/h-003/`                                                          | de       | H-004 — Rendering-Strategie                                   | `src/content/docs/de/04-hypotheses/h-004.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/de/04-hypotheses/h-004/`                                                          | de       | H-005 — JSON-LD und sichtbares HTML                           | `src/content/docs/de/04-hypotheses/h-005.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/de/04-hypotheses/h-005/`                                                          | de       | H-006 — Content-Architektur und RAG-Chunking                  | `src/content/docs/de/04-hypotheses/h-006.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/de/04-hypotheses/h-006/`                                                          | de       | H-007 — Dokumentstruktur und Retrieval-Qualität               | `src/content/docs/de/04-hypotheses/h-007.mdoc`                                                        | Hypothesis record (Markdoc) |
| `/de/04-hypotheses/`                                                                | de       | Hypothesen                                                    | `src/content/docs/de/04-hypotheses/index.md`                                                          | Section overview (Markdown) |
| `/de/05-experiments/analysis-plan/`                                                 | de       | Analyseplan für Experimente                                   | `src/content/docs/de/05-experiments/analysis-plan.md`                                                 | Markdown page               |
| `/de/05-experiments/design/`                                                        | de       | Versuchsdesign                                                | `src/content/docs/de/05-experiments/design.md`                                                        | Markdown page               |
| `/de/05-experiments/environments/`                                                  | de       | Testumgebungen                                                | `src/content/docs/de/05-experiments/environments.md`                                                  | Markdown page               |
| `/de/05-experiments/exp-001/`                                                       | de       | EXP-001 — Legacy- vs. moderne HTML-Architektur                | `src/content/docs/de/05-experiments/exp-001.mdoc`                                                     | Experiment record (Markdoc) |
| `/de/05-experiments/exp-002/`                                                       | de       | EXP-003 — Rendering-Strategie                                 | `src/content/docs/de/05-experiments/exp-003.mdoc`                                                     | Experiment record (Markdoc) |
| `/de/05-experiments/exp-003/`                                                       | de       | EXP-004 — Strukturierte Daten                                 | `src/content/docs/de/05-experiments/exp-004.mdoc`                                                     | Experiment record (Markdoc) |
| `/de/05-experiments/exp-004/`                                                       | de       | EXP-005 — Content-Architektur                                 | `src/content/docs/de/05-experiments/exp-005.mdoc`                                                     | Experiment record (Markdoc) |
| `/de/05-experiments/exp-005/`                                                       | de       | EXP-006 — Content-Extraktion                                  | `src/content/docs/de/05-experiments/exp-006.mdoc`                                                     | Experiment record (Markdoc) |
| `/de/05-experiments/`                                                               | de       | Experimente                                                   | `src/content/docs/de/05-experiments/index.md`                                                         | Section overview (Markdown) |
| `/de/05-experiments/metrics/`                                                       | de       | Metriken und Evaluation                                       | `src/content/docs/de/05-experiments/metrics.md`                                                       | Markdown page               |
| `/de/05-experiments/reproducibility/`                                               | de       | Reproduzierbarkeit                                            | `src/content/docs/de/05-experiments/reproducibility.md`                                               | Markdown page               |
| `/de/05-experiments/results/`                                                       | de       | Experiment-Ergebnisse                                         | `src/content/docs/de/05-experiments/results.md`                                                       | Markdown page               |
| `/de/05-experiments/test-cases-data/`                                               | de       | Testfälle und Testdaten                                       | `src/content/docs/de/05-experiments/test-cases-data.md`                                               | Markdown page               |
| `/de/06-evidence/conclusions/`                                                      | de       | Schlussfolgerungen                                            | `src/content/docs/de/06-evidence/conclusions.md`                                                      | Markdown page               |
| `/de/06-evidence/contradictions/`                                                   | de       | Widersprüchliche Evidenz                                      | `src/content/docs/de/06-evidence/contradictions.md`                                                   | Markdown page               |
| `/de/06-evidence/gaps/`                                                             | de       | Forschungslücken                                              | `src/content/docs/de/06-evidence/gaps.md`                                                             | Markdown page               |
| `/de/06-evidence/`                                                                  | de       | Erkenntnisse und Evidenz                                      | `src/content/docs/de/06-evidence/index.md`                                                            | Section overview (Markdown) |
| `/de/06-evidence/key-findings/`                                                     | de       | Zentrale Erkenntnisse                                         | `src/content/docs/de/06-evidence/key-findings.md`                                                     | Markdown page               |
| `/de/06-evidence/limitations/`                                                      | de       | Einschränkungen                                               | `src/content/docs/de/06-evidence/limitations.md`                                                      | Markdown page               |
| `/de/06-evidence/matrix/`                                                           | de       | Evidenzmatrix                                                 | `src/content/docs/de/06-evidence/matrix.md`                                                           | Markdown page               |
| `/de/07-guidelines/accessibility/`                                                  | de       | Barrierefreiheit                                              | `src/content/docs/de/07-guidelines/accessibility.md`                                                  | Markdown page               |
| `/de/07-guidelines/content-architecture/`                                           | de       | Content-Architektur                                           | `src/content/docs/de/07-guidelines/content-architecture.md`                                           | Markdown page               |
| `/de/07-guidelines/entities/`                                                       | de       | Entitätenarchitektur                                          | `src/content/docs/de/07-guidelines/entities.md`                                                       | Markdown page               |
| `/de/07-guidelines/extractability/`                                                 | de       | KI-Lesbarkeit und Extrahierbarkeit                            | `src/content/docs/de/07-guidelines/extractability.md`                                                 | Markdown page               |
| `/de/07-guidelines/`                                                                | de       | Frontend-Architektur-Leitlinien                               | `src/content/docs/de/07-guidelines/index.md`                                                          | Section overview (Markdown) |
| `/de/07-guidelines/performance/`                                                    | de       | Performance und technische Qualität                           | `src/content/docs/de/07-guidelines/performance.md`                                                    | Markdown page               |
| `/de/07-guidelines/rendering/`                                                      | de       | Rendering und Crawlability                                    | `src/content/docs/de/07-guidelines/rendering.md`                                                      | Markdown page               |
| `/de/07-guidelines/semantics-dom/`                                                  | de       | Semantisches HTML und DOM                                     | `src/content/docs/de/07-guidelines/semantics-dom.md`                                                  | Markdown page               |
| `/de/07-guidelines/structured-data/`                                                | de       | Strukturierte Daten                                           | `src/content/docs/de/07-guidelines/structured-data.md`                                                | Markdown page               |
| `/de/07-guidelines/templates/guideline/`                                            | de       | Vorlage für Guideline-Datensätze                              | `src/content/docs/de/07-guidelines/templates/guideline.mdoc`                                          | Template (Markdoc)          |
| `/de/07-guidelines/validation/`                                                     | de       | Validierung und Tests                                         | `src/content/docs/de/07-guidelines/validation.md`                                                     | Markdown page               |
| `/de/13-reference/glossary/`                                                        | de       | Glossar / Kompaktwissen                                       | `src/content/docs/de/13-reference/glossary.md`                                                        | Markdown page               |
| `/de/knowledge/`                                                                    | de       | Themenübersicht                                               | `src/content/docs/de/knowledge/index.md`                                                              | Section overview (Markdown) |
| `/de/knowledge/ai-systems/`                                                         | de       | KI-Suche und Informationssysteme                              | `src/content/docs/de/knowledge/ai-systems.md`                                                         | Markdown page               |
| `/de/knowledge/geo-and-ai-visibility/`                                              | de       | GEO und KI-Sichtbarkeit                                       | `src/content/docs/de/knowledge/geo-and-ai-visibility.md`                                              | Markdown page               |
| `/de/knowledge/website-architecture/`                                               | de       | Website- und Inhaltsarchitektur                               | `src/content/docs/de/knowledge/website-architecture.md`                                               | Markdown page               |
| `/de/knowledge/processing-and-evaluation/`                                          | de       | Beschaffung, Verarbeitung und Evaluation                      | `src/content/docs/de/knowledge/processing-and-evaluation.md`                                          | Markdown page               |
| `/de/knowledge/system-landscape/`                                                   | de       | Landschaft externer Informationssysteme                       | `src/content/docs/de/knowledge/system-landscape.md`                                                   | Markdown page               |
| `/de/`                                                                              | de       | Frontend-Architektur für KI                                   | `src/content/docs/de/index.mdoc`                                                                      | Dashboard (Markdoc)         |

**Additional research routes**

| Route                                              | Current ID | Source                                            |
| -------------------------------------------------- | ---------- | ------------------------------------------------- |
| `/en/04-hypotheses/h-002-semantic-html/`           | H-002      | `src/content/docs/en/04-hypotheses/h-002.mdoc`    |
| `/de/04-hypotheses/h-002-semantic-html/`           | H-002      | `src/content/docs/de/04-hypotheses/h-002.mdoc`    |
| `/en/05-experiments/exp-002-entity-relationships/` | EXP-002    | `src/content/docs/en/05-experiments/exp-002.mdoc` |
| `/de/05-experiments/exp-002-entity-relationships/` | EXP-002    | `src/content/docs/de/05-experiments/exp-002.mdoc` |

---

## 4. Project changes

The initial commit is **`899d7c9` — `Initial commit: bilingual research workspace`**, on branch `main`. The public repository is now [raynd/frontend-architecture-for-ai](https://github.com/raynd/frontend-architecture-for-ai), renamed from `raynd/research-fe-arch-guide`.

The pnpm consolidation was committed as **`ca53748`**, technical stabilization as **`39d3071`**, sidebar/README updates as **`ae16982`**, quality tooling/dependency updates as **`c2e8bbe`**, and trunk-based workflow documentation as **`27bfa28`**. The initial glossary and subsequent HtmlRAG/content-discovery additions were committed as **`afbdea2`**. Later research and navigation changes are recorded in [`PROJECT_CHANGELOG.md`](PROJECT_CHANGELOG.md). The tracked lockfile remains `pnpm-lock.yaml`. The earlier implementation phases in the changelog were reconstructed from work history because all of them preceded the first commit.

---

## 5. Technical quality

Historical stabilization results from 2026-11-04, before the glossary addition (counts below describe that snapshot). Glossary and subsequent research-page validation are recorded separately in `PROJECT_CHANGELOG.md`:

| Check                          | Command / method                                                               | Result                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ------------------------------ | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Dependency installation        | `pnpm install --frozen-lockfile`                                               | **Succeeded**, lockfile unchanged, no dependencies added. Verified in the existing environment; not a clean-room reinstall.                                                                                                                                                                                                                                                                                                                           |
| Type and Astro diagnostics     | `pnpm run check`                                                               | **0 errors, 0 warnings, 0 hints** (9 files)                                                                                                                                                                                                                                                                                                                                                                                                           |
| Production build               | `pnpm run build`                                                               | **Complete.** 129 pages. Warnings: no custom 404 content entry; sitemap skipped when `site` is unset.                                                                                                                                                                                                                                                                                                                                                 |
| Production build with origin   | `SITE_URL=<placeholder> pnpm run build`                                        | **Complete.** Sitemap generated with 128 URLs.                                                                                                                                                                                                                                                                                                                                                                                                        |
| Content warning                | build log                                                                      | `Entry docs → 404 was not found`. Non-fatal; the built-in 404 is used.                                                                                                                                                                                                                                                                                                                                                                                |
| Internal links and SEO targets | Ad-hoc Node script over test-origin `dist/**/*.html`, not added to the project | 12,050 same-origin references checked. **0 broken documentation links or fragment targets.** Four unresolved canonical/alternate targets on the built-in 404 page; see below.                                                                                                                                                                                                                                                                         |
| Translation coverage           | EN/DE file-path comparison                                                     | **64/64 paired**, no missing translations, no translation-pending notices in use                                                                                                                                                                                                                                                                                                                                                                      |
| Translation structure          | H-001 EN/DE comparison                                                         | German now has separate supporting-literature and existing-evidence sections, matching English. No hypothesis or research classification changed.                                                                                                                                                                                                                                                                                                     |
| Sidebar subgroups              | Generated sidebar on all documentation pages                                   | Localized Journal and Templates groups; all **64 routes per locale** remain reachable.                                                                                                                                                                                                                                                                                                                                                                |
| Three-level navigation         | Existing external Playwright + system Chrome, production preview               | EN/DE at 1440/390/320 px: translated area → Architecture → page ancestry, progressive indentation, active-link styling, expanded active ancestors, Enter/Space disclosure, Tab/Shift+Tab link traversal, Enter navigation and mobile menu Enter/Escape all passed. All 128 built documentation pages have exactly one correct active link and all 64 locale-specific sidebar links, without duplicates. No horizontal page overflow at tested widths. |
| Research status legend         | EN/DE definitions and canonical attributes                                     | Definitions are equivalent and scope-limited; canonical status/evidence attributes match across all paired pages. Researcher approval of definitions remains outstanding.                                                                                                                                                                                                                                                                             |
| SEO output                     | All 128 documentation pages in test-origin build                               | Correct HTML language, self-canonical and EN/DE/x-default alternates; sitemap has 128 URLs and 256 alternates. Final build without `SITE_URL` has no sitemap or canonical/alternate output.                                                                                                                                                                                                                                                           |
| Identical EN/DE titles         | Title comparison                                                               | “Motivation” and “Evaluation”. Both are valid German words, so these are not missing translations.                                                                                                                                                                                                                                                                                                                                                    |
| Unused dependencies            | Imports and scripts vs. `package.json`                                         | **None detected.** All four runtime packages are imported in config files; `@astrojs/check` and `typescript` are used by `astro check`.                                                                                                                                                                                                                                                                                                               |

### 5.1 Configuration issues and observations

1. **No production `site`.** Without `SITE_URL`, the build has no canonical URLs, no `hreflang` and no sitemap. This matters for GEO/AEO publication.
2. **Package manager consolidated.** The original two-lockfile issue is resolved: `package-lock.json` was removed, and pnpm `11.25.0` is pinned in `package.json`.
3. **Sidebar subgroup localization resolved.** Explicit Starlight groups translate Architecture, Journal and Templates without changing routes. New direct pages in sections 03 and 07 must be listed in `sectionItems` in `astro.config.mjs`; Architecture pages belong in that group's `items`. Journal/Templates contents remain automatic.
4. **`__collectHeading` attribute leak.** 24 Markdoc-rendered pages contain a `__collectHeading` attribute on headings in the output HTML. This originates in `@astrojs/markdoc`/`starlight-markdoc` heading collection, not in project code. It is harmless to rendering but is invalid HTML noise.
5. **Root redirect is client-side.** On static hosts, `/` is a meta-refresh page, not an HTTP 301. Configure a host-level redirect at deployment if crawlers matter.
6. **No CI, deployment or automated tests.** Link checks, HTML validation and accessibility checks are currently manual.
7. **Dependency pinning.** All direct packages, including TypeScript 6.0.3, are pinned exactly. TypeScript 7.0.2 is newer but outside `@astrojs/check`'s `^5 || ^6` and Volar's `<7` peer ranges. Biome 2.6.4 is retained because 2.6.5 is too recent for pnpm's active release-age policy; no exceptions were added. Other direct dependencies already match their registry latest tags.
8. **Custom 404 metadata.** An origin-enabled test build emits canonical/alternate links for `/404/`, `/en/404/` and `/de/404/` from `dist/404.html`, although those routes are not generated; its `x-default` points to `/en/404/`. The page content now comes from `src/pages/404.astro` and Starlight's shared layout, with Starlight's injected route disabled. Correct the 404 metadata before publication; normal documentation routes and the sitemap are unaffected.
9. **Refactored navigation browser review.** Desktop and mobile interaction checks for the 2026-12-03 navigation remain outstanding; the browser test was redirected to a sign-in page. Generated routes, sidebar links, fragments and Pagefind results were checked separately.

### 5.2 Controlled evaluation readiness

The workspace is ready as a **local static baseline for an initial controlled technical evaluation**, not as evidence of improved GEO/AEO outcomes. Installation consistency, build, locale pairing, navigation and documentation metadata have been checked. Freeze the source revision, dependency lockfile, fixture content, tool versions, metrics and analysis plan before collecting observations. No experiment was executed in this review. Production publication still requires a real `SITE_URL` and resolution of the 404 metadata issue; the status definitions await researcher approval.

---

## 6. Relevance for GEO/AEO research

The site itself is a usable **test subject** for the research questions because its output is fully static and inspectable:

| Research area               | Relevant implementation aspect                                                                                                                                                          |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| RQ1 Semantic HTML           | Landmarks from Starlight; `section`, `article`/`hgroup`, `dl`, `time`, `progress`, `nav`, captioned tables with `th scope` from Markdoc tags; no content-area `<div>`s on the dashboard |
| RQ2 Rendering               | 100 % SSG: all content is present in the initial HTML response; client JS is limited to search and TOC enhancements                                                                     |
| RQ3 Structured data         | **Not implemented.** No JSON-LD or Schema.org output exists yet.                                                                                                                        |
| RQ4 Content architecture    | Stable IDs, consistent heading templates per record type, section-scoped pages, Pagefind chunking as a local retrieval reference                                                        |
| Localization and provenance | `lang`, canonical, `hreflang` and the sitemap are available once `SITE_URL` is set; no author/organization metadata is emitted                                                          |

---

## 7. How to extend

- **New English page:** add `src/content/docs/en/<section>/<slug>.md` (or `.mdoc`) with `title`/`description` frontmatter. Add Knowledge pages and direct pages in sections 03, 04, 05 and 07 to the appropriate explicit sidebar items in `astro.config.mjs`; order research records by canonical ID. Other sections and Journal/Templates contents remain autogenerated.
- **German translation:** add the same relative path under `src/content/docs/de/`. Keep IDs, `value`/`level` attributes and links (with `/de/` prefixes) aligned.
- **Markdoc research object:** use `{% research-status value="…" label="…" /%}` and `{% evidence level="…" label="…" /%}` with canonical values. New tags belong in `markdoc.config.mjs` with attribute schemas.
- **Validate:** run `pnpm run check && pnpm run build`.
