# Repository name and positioning

## Recommendation and current status

Keep **Frontend Architecture for AI**, subtitled **Research & Knowledge Framework**, with the description “Evidence-based web and content architecture for the AI era.” The name accommodates frontend and content architecture, external information systems and evolving research beyond GEO/AEO. GEO, AEO, SEO and visibility remain important applications and outcomes, not promises of improved rankings or citations.

The broader title can sound like frontend development _using_ AI, or imply validated recommendations already exist. The subtitle, scope statement and explicit provisional research status should clarify that this is research into how web architecture relates to AI-powered information systems, not a catalog of proven AI optimizations.

**Recommended repository name:** `frontend-architecture-for-ai`. Authenticated GitHub metadata checked on 2026-12-03 identifies the current repository as [`raynd/frontend-architecture-for-ai`](https://github.com/raynd/frontend-architecture-for-ai); it is already occupied by this project, not an available name awaiting registration. The legacy `raynd/research-fe-arch-guide` web URL returned HTTP 301 to the current repository, and GitHub's API resolved the old name to the new full name. The local `origin` already points to `https://github.com/raynd/frontend-architecture-for-ai.git`. These observations predate this review's changes; **no rename was performed during this review**.

## Affected references and configuration

- `PROJECT_CHANGELOG.md` retains the old URL as historical context; `PROJECT_MAP.md` names both old and current repositories. Preserve historical references deliberately; update active references to the current URL when encountered.
- The README's shields are static start/status badges, not repository-specific GitHub badges. No tracked `.github/workflows/` configurations or `CNAME` files were found. External badges, integrations, bookmarks, citations and other clones are outside this checkout and were not inventoried.
- `package.json` already uses `frontend-architecture-for-ai` in the current working tree; `pnpm-lock.yaml` remains the sole lockfile. The package is private. Astro's localized title, fallback description and bilingual dashboard branding have already been updated in the working tree.
- GitHub metadata reports Pages disabled; `astro.config.mjs` uses optional `SITE_URL`, with no deployment origin configured. A future host, Pages project-site path, custom domain, sitemap and canonical URLs need separate review. Do not invent a deployment origin.

## Redirect and migration considerations

GitHub documents redirects for repository web traffic and old Git clone/fetch/push URLs, but recommends updating local remotes. Project-site URLs are an exception; GitHub Actions hosted at a renamed repository are not redirected, and reusing the old repository name breaks its redirects. See [GitHub's rename documentation](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository). The observed HTTP redirect alone does not verify every external link, Git operation or integration.

For other clones still using the old URL, owners can inspect `git remote -v`, then update the appropriate remote, for example:

```sh
git remote set-url origin https://github.com/raynd/frontend-architecture-for-ai.git
git remote -v
```

Audit external references, integrations and any deployment configuration; notify collaborators and check their access. If a **different future rename** is proposed, first obtain explicit approval, check the candidate name and affected integrations, then an authorized owner/admin can use GitHub repository **Settings → Repository Name → Rename**. Verify the resulting URL, redirects, remotes, CI and actual deployed host afterward. No further rename is needed for the name recommended here.
