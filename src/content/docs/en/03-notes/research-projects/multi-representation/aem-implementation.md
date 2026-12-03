---
title: AEM as a Cloud Service implementation
description: Proposed AEM architecture, generation strategies and publication safeguards.
---

**Case study, not an Adobe product feature or deployed implementation.** Adobe's applicable documentation and limits are in [sources](/en/03-notes/research-projects/multi-representation/sources/). No native AEM `llms.txt` generator was verified.

## Documented building blocks

AEM uses JCR/Oak for content, Sling resources and rendering; Sites pages are composed from components and templates. Sling Models can expose content/logic to HTL for HTML. Content Fragment Models describe structured, page-independent content; fragments can be delivered through GraphQL or the JSON Content Fragment Delivery OpenAPI on Preview/Publish. A fragment response is **not** automatically a complete rendered Sites page: template content, inherited components, personalization, commerce data and runtime state may be elsewhere.

The Delivery OpenAPI documentation says activation may require an Adobe Support request, describes CDN caching with fixed headers and 429/`Retry-After`, and says repository ACL-based authorization is not supported there. Verify current entitlement and security requirements. Adobe's Sling Model Exporter tutorial describes JSON export for AEM 6.4/6.5; its applicability and configuration in a particular Cloud Service project require verification, and Markdown export would be custom.

## Three candidate approaches

| Approach                       | Feasibility and completeness                                                                                                                                                    | Operations, performance and divergence                                                                                                                                |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Structured model → Markdown | Custom generator from published fragment APIs or an explicitly designed page/component export. Typed fields can retain entity IDs; page assembly and references must be mapped. | Potentially avoids HTML extraction; model and serializer maintenance, API limits, snapshots and shared dependencies matter. Content outside the model can be missing. |
| 2. Published HTML → Markdown   | Custom fetch, optional browser rendering and conversion of approved public pages. Includes rendered composition in the chosen state.                                            | Extraction and JS execution cost, noisy templates, parser loss, permissions and cache age can cause errors. A snapshot is not all user states.                        |
| 3. Hybrid                      | Custom model projection with selected rendered-page checks or supplementation, joined by stable page/entity IDs and locale.                                                     | More complete in some cases, but highest reconciliation complexity; define field ownership and conflicts rather than silently merging incompatible states.            |

None is inherently more accurate or less expensive without measurements. Compare the same published facts, locales, canonical URL and revision; track legal text, media descriptions, tables and relationships.

## Reference architecture and lifecycle

```text
Author: models + page/component composition + approvals
        | publish/unpublish (content and referenced dependencies)
Publish: HTML via Sling/HTL -----> Dispatcher -----> Adobe CDN -----> browser/crawler
         published fragment/API ----\
         published HTML snapshot ---+--> custom generator / reconciler
                                    |    -> versioned public artifacts: Markdown,
                                    |       optional llms.txt, metadata/JSON-LD
                                    |    -> validation + release + cache strategy
                                    +--> audit manifest + monitoring
Cloud Manager: deploys customer code/configuration, not each editorial publication
```

The model is conceptual: the external generator, artifact store, routing, events and invalidation are **custom**. Choose a public-serving location and access-control design before implementation; do not expose author-only or personalized content. The HTML URL can be the canonical browser-facing URL; canonical behavior for alternate files must be tested with each consumer, not assumed.

1. Publish all required content and models; confirm the target published revision is available, not merely an author event. Resolve page dependencies, locale and eligibility; record revision and source timestamps.
2. Enqueue idempotent work keyed by page, locale and revision. Adobe documents AEM Events/Adobe I/O subscription options but does not guarantee complete event transport; verify required event types in the actual environment. Reconcile periodically against a published inventory, handle missed/duplicate/out-of-order events and retry with backoff.
3. Generate to a staging location. Check fact, entity, link, language and publication parity; fail visibly on missing dependencies or errors. Publish a coherent manifest and artifacts only after checks pass. On unpublish, expiry or access change, remove or restrict derivatives and invalidate affected references.
4. Configure/test Dispatcher and CDN separately: a page flush does not prove every dependent representation or CDN cache is fresh. Determine TTL, stale behavior and versioning for each output; monitor publication-to-visibility latency and failed invalidations. Keep authorization and private responses out of shared caches.

## Trigger choices

**After publication** is the preferred candidate for frequently edited public content, with reconciliation and an explicit consistency window. **Scheduled** generation is simpler but bounded by schedule and missed-change handling. **Build-time** suits versioned documentation deployed with code, not independently published content. **Request-time** avoids a separate stored artifact but adds latency/load and must handle failures, caching and permissions; it does not guarantee freshness if upstream APIs are cached. Hybrid triggers may be appropriate.

For in-AEM background processing, Adobe recommends resumable Sling Jobs and its jobs scheduler; execution is at least once, so handlers must be idempotent. Adobe warns against the Sling Commons Scheduler for guaranteed scheduling, ephemeral filesystem persistence, relying on local observation events, reverse replication and custom replication agents. Deploy AEM code/config through Cloud Manager; an external service has its own separately governed deployment.
