# Architecture review and refinement

Reviewed 2026-12-03 against the current working tree, including branding changes already present when this review began.

## Initial assessment

The refactoring at `d5e25ab` established three Knowledge domains, separated them from the research lifecycle and guidelines, and retained locale-paired routes and research IDs. Its subject maps already distinguish the website from external systems and describe possible stages without claiming a universal provider pipeline. They needed more explicit paths from topic to research record and guidance. The guideline policy required claim-specific support, but did not yet name the different bases for recommendations. Root documentation and branding needed a current, shared account.

The target GitHub repository name was already in use by this project before this review; the old name redirected to it. Existing uncommitted branding changes were preserved.

## Refinements

- Expanded the README's motivation, scope, audience and Knowledge → Research → Guidelines explanation. Updated the project map and changelog without rewriting historical records.
- Added bilingual links from the three existing domain maps to relevant literature, `PAPER-001`–`PAPER-003`, proposed `H-001`–`H-006` and `EXP-001`–`EXP-005` where relevant, evidence, and guideline areas. These are navigational relationships, not claims that the studies validate the hypotheses. Added future-topic candidates rather than empty pages.
- Distinguished standards-based, evidence-supported and experimental recommendation bases in both guideline indexes; expanded both templates with classification, maturity, implementation examples and limitations. Evidence level, priority and approval remain separate.
- Preserved routes, canonical IDs, schemas and research statuses. No new Knowledge subject page, finding, experiment result, approved guideline or dependency was added.
- Documented the already completed repository rename, its implications and conditional migration steps in [the rename proposal](REPOSITORY_RENAME_PROPOSAL.md). This review did not rename the repository.

## Validation performed

- `pnpm run validate` passed Biome, Prettier, Astro/TypeScript diagnostics (zero errors, warnings or hints) and the production build. The build reported 155 pages and indexed 156 HTML files; it warned that the sitemap was skipped because `SITE_URL` was unset.
- An ad hoc check of 156 generated HTML files examined 16,465 internal links and fragments: zero missing targets. The 77 English and 77 German content paths matched. This checks targets and paths, not translation quality or external URLs.
- Headless Chrome 158 against the local production preview: desktop sidebar visibility, active Knowledge link, expansion and collapse with Enter, Tab movement and a visible focus outline passed; the mobile menu opened and a Knowledge link navigated. EN/DE switching on the AI systems page, title/description presence in both languages on that page, and Pagefind title searches for all four Knowledge pages in both languages passed. These targeted checks are not a full accessibility, visual, browser or device audit.
- GitHub authenticated lookup returned `raynd/frontend-architecture-for-ai`; the old web URL returned HTTP 301 to the new URL. Repository metadata reported Pages disabled. No experiment was run.

## Remaining recommendations

- Build subject pages incrementally only when existing or newly appraised sources support a distinct synthesis. Continue maintaining links and explicitly mark absent findings and guidance; a domain need not have an approved guideline.
- Complete the planned literature review, obtain approvals and permissions for proposed experiments, and evaluate evidence before approving guidelines. The two existing level-C matrix rows are indirect, claim-specific assessments, not project findings.
- Before publication choose an approved `SITE_URL` and resolve the documented custom 404 canonical/alternate targets. Test the actual host, redirects and metadata; no production origin is configured.
- Extend browser and accessibility testing across devices, browsers, states and assistive technologies; the targeted checks above do not establish full conformance. Research and provider documentation must be rechecked as products change.
