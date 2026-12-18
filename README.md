# Frontend Architecture for AI

**Research & Knowledge Framework**

Evidence-based web and content architecture for the AI era.

![Project started: 2026-11-04](https://img.shields.io/badge/started-2026--11--04-blue)
![Research phase: planning](https://img.shields.io/badge/research-planning-yellow)
![Workspace status: in development](https://img.shields.io/badge/workspace-in_development-orange)

A local-first, bilingual (English/German) research workspace for investigating how frontend and content architecture relate to the discovery, acquisition, extraction, interpretation, retrieval, comparison and downstream use of website information by external information systems.

**Project status:** Started on November 4, 2026. H-001 and EXP-001 are being prepared as the active research focus; other registered hypotheses and experiments are planned. No experiments have been executed, and the hypotheses and architecture guidelines remain provisional. The documentation site is bilingual; this README is primarily English.

## Motivation and scope

Websites serve people and browsers, but their information may also be discovered, acquired, processed, indexed, retrieved, compared or represented by search engines, AI search and answer products, shopping assistants, comparison portals, enterprise systems, crawlers, scrapers, browser agents, and retrieval or knowledge-base applications. These systems do not share one access path: they may use public crawling, direct URL fetching, browser-rendered pages, feeds, APIs, partner integrations, existing indexes or permissioned connectors. The website controls only part of a particular route; provider behavior and downstream effects require separate investigation. Read the [research introduction](src/content/docs/en/01-foundation/introduction.md) for the full scope and evidence boundaries.

Web scraping is one practical context: automated systems obtain and process website information, then may extract content, entities and relationships for downstream AI comprehension. Frontend architecture may affect what those systems can recover and use, not merely whether they can download HTML. Scraping, search-engine processing and AI-agent workflows overlap but are not interchangeable; they may use different acquisition and processing paths.

GEO, AEO, SEO, zero-click search and AI visibility are application domains or possible outcomes, not the entire technical scope. The work also covers DOM structure and task-defined noise, rendering and content availability, structured data and feeds, normalization, segmentation, retrieval and source attribution. Accessibility, performance, maintainability and conventional SEO are relevant where a research question or design calls for them, not automatic outcomes of every experiment. This workspace is intended for frontend and content architects, developers, information architects and researchers evaluating those relationships.

## Research scope

The [Knowledge map](src/content/docs/en/knowledge/index.md) separates external information systems, website/content architecture, and acquisition, processing and evaluation. Its [system landscape](src/content/docs/en/knowledge/system-landscape.md) presents provider-independent categories, possible acquisition routes and a non-mandatory processing model; [GEO and AI visibility](src/content/docs/en/knowledge/geo-and-ai-visibility.md) scopes audit and visibility claims. The Research Workspace retains the lifecycle from research foundation and literature through notes, hypotheses, experiments and evidence. Architecture Guidelines are a separate practical layer: recommendations require traceable support, scope, limitations and validation; provisional candidates are not established findings.

The goal is evidence-based frontend and content architecture guidance, not a collection of SEO recommendations. The documentation stack is Astro with Starlight and Markdoc, with Markdown for free-form notes and Markdoc for validated research objects. Content is local-first, bilingual and maintained in the repository; research pages remain the source of truth.

## Research hypotheses

| ID                                                    | Research area                                    | Status  |
| ----------------------------------------------------- | ------------------------------------------------ | ------- |
| [H-001](src/content/docs/en/04-hypotheses/h-001.mdoc) | HTML architecture and AI content processing      | Active  |
| [H-002](src/content/docs/en/04-hypotheses/h-002.mdoc) | Semantic HTML and entity–attribute relationships | Planned |
| [H-003](src/content/docs/en/04-hypotheses/h-003.mdoc) | DOM hierarchy and content extraction             | Planned |
| [H-004](src/content/docs/en/04-hypotheses/h-004.mdoc) | Rendering strategy and content availability      | Planned |
| [H-005](src/content/docs/en/04-hypotheses/h-005.mdoc) | JSON-LD and equivalent visible HTML              | Planned |
| [H-006](src/content/docs/en/04-hypotheses/h-006.mdoc) | Content architecture and RAG chunking            | Planned |
| [H-007](src/content/docs/en/04-hypotheses/h-007.mdoc) | Document structure and retrieval quality         | Planned |

See the [hypotheses index](src/content/docs/en/04-hypotheses/index.md). Active means preparation, not confirmation; H-001 remains evidence level D.

H-003 is deferred until a matched hierarchy and section-association test is designed. H-007's retrieval prediction is consolidated into H-006 as a separately measured outcome; its original record, Planned status and level D remain available for traceability. EXP-001 only partially addresses broad H-001 through a composite comparison; EXP-002, EXP-003, EXP-004 and EXP-005 are scoped tests of H-002, H-004, H-005 and H-006 respectively, conditional on their documented design and approval gates.

## Experiments

| ID                                                         | Experiment                             | Main objective                                                            | Status  |
| ---------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------- | ------- |
| [EXP-001](src/content/docs/en/05-experiments/exp-001.mdoc) | Legacy vs. modern HTML                 | Compare composite architectures and content processing                    | Active  |
| [EXP-002](src/content/docs/en/05-experiments/exp-002.mdoc) | Semantic HTML and entity relationships | Test markup and grouping with synthetic products; evaluate downstream RAG | Planned |
| [EXP-003](src/content/docs/en/05-experiments/exp-003.mdoc) | Rendering strategy                     | Compare CSR, SSR and SSG content availability                             | Planned |
| [EXP-004](src/content/docs/en/05-experiments/exp-004.mdoc) | Structured data                        | Compare equivalent visible HTML with and without JSON-LD                  | Planned |
| [EXP-005](src/content/docs/en/05-experiments/exp-005.mdoc) | Content architecture                   | Compare source structures, chunk context and retrieval                    | Planned |
| [EXP-006](src/content/docs/en/05-experiments/exp-006.mdoc) | Content extraction case study          | Compare extraction and structure in one matched local page pair           | Planned |

The research priority is EXP-001 → EXP-002 → EXP-003 → EXP-004 → EXP-005, with EXP-006 conditional on review of EXP-001's lessons, parity, tools and limitations. This is not a mandatory processing pipeline. EXP-002–EXP-005 propose controlled contrasts; EXP-001 and EXP-006 compare bundled architecture changes, not isolated features. EXP-006 is not an independent replication if source material overlaps. See the [experiments index](src/content/docs/en/05-experiments/index.md), [experimental design](src/content/docs/en/05-experiments/design.md), [methodology](src/content/docs/en/01-foundation/methodology.md) and [metrics](src/content/docs/en/05-experiments/metrics.md).

Research filenames match their canonical IDs. Existing numbered record URLs retain their original subjects, so their route numbers may differ from their filenames and IDs; explicit frontmatter slugs preserve those URLs. The new H-002 and EXP-002 retain descriptive routes. See the [project map](PROJECT_MAP.md) for the crosswalk.

## Current research focus

H-001 and EXP-001 investigate whether legacy and modern HTML architectures differ in extraction quality and completeness, signal-to-noise, preservation of entities, attributes and relationships, structural and contextual preservation, and downstream understanding of extracted content. The material comprises six paired local pages from one source website, comparing a legacy implementation with a modern reconstruction. Content parity must be verified; the experiment has not been executed and has no results.

The bilingual [EXP-001 record](src/content/docs/en/05-experiments/exp-001.mdoc) / [EXP-001-Dokumentation](src/content/docs/de/05-experiments/exp-001.mdoc) contains the harness development plan and review gates. The [harness README](experiments/exp-001/README.md) describes the preliminary structural tool and its current limitations; study captures and the local Python environment remain Git-ignored.

**Deutsch:** Web Scraping ist ein praktischer Kontext für die automatisierte Beschaffung und Verarbeitung von Website-Informationen. Zugriff, Inhalts- und semantische Informationsextraktion sowie nachgelagertes KI-Verständnis sind zu unterscheiden. EXP-001 vergleicht sechs lokale Legacy-/Moderne-Seitenpaare; Inhaltsparität und Ground Truth müssen noch geprüft werden. Der [Implementierungsplan](src/content/docs/de/05-experiments/exp-001.mdoc) beschreibt Entwicklungsphasen und Freigaben; das [Harness-README](experiments/exp-001/README.md) erläutert das vorläufige Strukturwerkzeug. Das Experiment wurde noch nicht durchgeführt.

## Run locally

Requires Node.js `>=22.23.4` and pnpm `11.25.0` (pinned in `package.json`).

Use pnpm exclusively; `pnpm-lock.yaml` is the authoritative dependency lockfile.

```sh
pnpm install
pnpm run dev
```

Build and preview:

```sh
pnpm run build
pnpm run preview
```

## Code quality and Git hooks

`pnpm install` runs Husky's `prepare` script to install the local Git hooks:

| Hook         | Check               | Scope                                                                                                                       |
| ------------ | ------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `pre-commit` | lint-staged         | Biome fixes staged JS/TS, JSON and CSS; Prettier formats staged Astro, Markdown/Markdoc and YAML.                           |
| `commit-msg` | commitlint          | Requires Conventional Commits, for example `feat(navigation): group architecture notes` or `docs: clarify research status`. |
| `pre-push`   | `pnpm run validate` | Biome, Prettier, Astro/TypeScript diagnostics and production build across the project.                                      |

Use `pnpm run lint:fix` for Biome fixes, `pnpm run format` for Prettier formatting, and `pnpm run validate` for the full check. Local `research_resources/` material is ignored by Git and excluded from Biome, Prettier, and Astro/TypeScript checks. Biome and Prettier have non-overlapping file ownership. Biome checks lint and formatting rules, **not TypeScript types**; `astro check` checks types, including Astro components. Markdoc uses Prettier's Markdown parser with embedded-language formatting disabled; do not treat formatting as Markdoc schema validation.

Generated files, local notes and the unmodified vendored Google skill are excluded. The pnpm lockfile is generated by pnpm, not formatted manually. Hooks provide fast local feedback but can be bypassed and are not a substitute for CI or branch protection; neither is configured yet. Existing historical commit messages are not rewritten.

## Git workflow: lightweight trunk-based development

`main` is the primary and normally active development branch. Small research-content changes may be committed directly: notes, literature and verified references, hypothesis refinements, findings, evidence assessments, guidelines, translations and corrections. Keep commits small, coherent and traceable; update paired EN/DE content together and preserve research IDs. A successful build validates the workspace, not the scientific claim.

Start routine work from a clean working tree:

```sh
git switch main
git pull --ff-only origin main
# Edit and review the relevant files.
git add <specific-files>
git diff --cached
git commit -m "docs(research): refine H-001 validation notes"
git push origin main
```

The existing hooks run on every branch: staged-file checks before commit, Conventional Commits validation for the message, and full validation before push. Fix failures rather than disabling hooks. If the pull or push cannot fast-forward, reconcile the histories before retrying; do not force-push shared `main`.

Use a short-lived branch and a Pull Request when isolation or review is valuable: larger architecture changes, new components or navigation, significant refactoring, experimental tooling, or substantial research changes needing review. Branch examples are `feature/...`, `experiment/...`, `refactor/...` and `fix/...`. These are temporary prefixes, not permanent branches. There is no `develop` or `release` branch and no branch/PR requirement for routine content edits.

```sh
git switch main
git pull --ff-only origin main
git switch -c feature/describe-the-change
# Edit, stage specific files and commit with a Conventional Commit message.
git push -u origin feature/describe-the-change
# Open a PR targeting main; review and merge while main is buildable.
git switch main
git pull --ff-only origin main
# Delete the merged temporary branch locally and on GitHub.
```

Use standard Conventional Commit types, such as `docs`, `feat`, `fix`, `refactor`, `test` and `chore`; optional scopes can identify research areas (`literature`, `hypotheses`, `evidence`) or the platform. Record source references, affected object IDs and reasons for changes where relevant. Experiments and literature assessments must remain explicitly provisional until documented evidence justifies a status change. The workflow is a team convention, not a new branch-enforcement hook.

## Research workflow

Content in `src/content/docs/` is the source of truth. Use Markdown (`.md`) for free-form notes and Markdoc (`.mdoc`) for structured hypotheses, experiments, and research objects. No database or external CMS is required.

The [Knowledge map](src/content/docs/en/knowledge/index.md) connects subject-oriented explanations; the research workspace organizes foundation, literature, notes, hypotheses, experiments, and evidence. Architecture guidelines remain a separate practical entry point. English is the default locale at `/en/`; German is at `/de/`. Starlight supplies the language selector and links equivalent pages when a translation exists.

Knowledge has three domains: AI search and information systems; website and content architecture; and acquisition, processing and evaluation. **Knowledge → Research → Guidelines** connects technical context to sources and testable claims, then to practical guidance only where its scope and support justify it. The [guideline policy](src/content/docs/en/07-guidelines/index.md) distinguishes standards-based requirements, evidence-supported recommendations and experimental candidates; none of those labels substitutes for claim-specific evidence or establishes an AI-search effect.

Pages share the same filenames under `src/content/docs/en/` and `src/content/docs/de/`. This gives Starlight page-level translation pairing and English fallback with a visible untranslated notice if a translation is not yet available. Keep research IDs, statuses, and evidence classifications identical across locales; translate only their displayed labels. The literature register contains three targeted source appraisals, and the evidence matrix contains two claim-specific C assessments of indirect evidence. No project findings or experiment results have been recorded; the active and planned research remains provisional.

Object IDs are shared across languages. Existing IDs (`H-001`–`H-007` and `EXP-001`–`EXP-006`) are preserved; use these prefixes for new research objects:

| Prefix      | Meaning                              |
| ----------- | ------------------------------------ |
| `PAPER-###` | Literature source or paper appraisal |
| `H-###`     | Hypothesis                           |
| `EXP-###`   | Experiment                           |
| `FIND-###`  | Research finding                     |
| `FE-###`    | Frontend architecture guideline      |

`###` represents a numeric identifier, not a status or evidence level.

Markdoc has one shared configuration; its status and evidence schemas are language-independent, while localized labels are supplied by each content file.

The [project map](PROJECT_MAP.md) describes the current implementation; the [changelog](PROJECT_CHANGELOG.md) records its history.

## Adding localized content

1. Add an English page under `src/content/docs/en/`, using a stable filename and locale-prefixed internal links such as `/en/01-foundation/questions/`.
2. Add the equivalent German file at the same relative path under `src/content/docs/de/`. Translate prose and frontmatter, but keep the filename, research IDs, status values, and evidence classifications aligned.
3. For Markdoc research records, use the shared tags and schemas. Keep canonical values such as `value="Proposed"` and `level="D"`; pass a translated `label` for German display.
4. Run `pnpm run check` and `pnpm run build`.

The Starlight sidebar uses localized page titles and translated group labels. Knowledge pages and direct pages in sections 03, 04, 05 and 07 are listed in `astro.config.mjs`; add their new page slugs explicitly. Other sections and subgroup contents are autogenerated. Hypotheses and experiments follow canonical ID order, which can differ from legacy route order.

## Frontend agent skill

The project includes Google's [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) as a GitHub Copilot project skill at `.github/skills/modern-web-guidance/`. It guides agents to consult current browser-platform practices before implementing relevant HTML, CSS, accessibility, performance, and client-side JavaScript changes. The skill uses Google's published CLI on demand; it adds no project dependency. Its source revision, attribution, and license are recorded alongside the skill.

The CLI can send anonymous usage data, including guide IDs and generated search queries, to Google. To opt out for a shell session, set `DISABLE_TELEMETRY=1` before running the CLI.

## Search engines and canonical URLs

Set `SITE_URL` to the canonical deployment origin when building for publication, for example `SITE_URL=https://research.example.org pnpm run build`. Starlight then emits absolute canonical and `hreflang` alternate URLs; no deployment hostname is hard-coded into local development. The sitemap uses the same Astro `site` value.

EXP-001 has a preliminary local Python environment, Chromium and structural measurement tool for preparation, as documented above. A portable dependency specification and the remaining acquisition, extraction and evaluation stages are not yet approved or implemented; other experimental tools remain deferred.

## AI agent setup

GitHub Copilot's always-on repository guidance is in `.github/copilot-instructions.md`. For focused work on the research workspace, select **Frontend Research Architect** from the Copilot agent picker; its profile is `.github/agents/frontend-research-architect.agent.md`. The profile builds on the Google Modern Web Guidance skill in `.github/skills/modern-web-guidance/` rather than duplicating it. A separate prompt file is unnecessary for this persistent project role; add `.github/prompts/*.prompt.md` only for repeatable, user-invoked task templates.

## Stack and compatibility

- Astro `7.4.14`
- Astro Starlight `0.43.2`
- `@astrojs/markdoc` `2.1.6`
- Starlight Markdoc preset `0.7.0`
- TypeScript `6.0.3` (TypeScript 7 is not yet supported by the current Astro checking toolchain)

Versions are pinned in `package.json` and kept together according to the package peer-dependency ranges. The Starlight Markdoc preset is the official Starlight package. As of the initial workspace setup (2026-11-04), Starlight's official Markdoc authoring guide still labels the Astro Markdoc integration experimental; this project uses the officially documented integration and records that maturity caveat.

Official references:

- [Astro Markdoc integration](https://docs.astro.build/en/guides/integrations-guide/markdoc/)
- [Starlight Markdoc authoring](https://starlight.astro.build/guides/authoring-content/#markdoc)
- [Starlight manual setup](https://starlight.astro.build/manual-setup/)

Set Astro's `site` option to the real deployment URL before publishing so the generated sitemap has the correct origin.
