---
title: GEO & AI Visibility
description: Scope GEO and AI visibility as application domains with provider-specific, measurable outcomes.
---

Generative Engine Optimization (GEO) is used for work intended to improve how information or entities are discovered, represented, retrieved, or cited in generative search and answer experiences. Answer Engine Optimization (AEO) is used for adjacent answer-oriented discovery. Neither term names one standardized intervention, metric, or system architecture. Their meaning and measurement must be stated for each study.

## Relationship to adjacent fields

- **SEO** concerns discoverability and presentation in conventional search as defined by a particular engine and task. Search foundations can also matter to search-grounded generative features.
- **GEO** is an application label for generative search visibility, representation, retrieval, recommendation or attribution. It is not a universal technical standard.
- **AEO** is used inconsistently for answer-oriented optimization; define the target answer system and outcome rather than treating AEO as one score.
- **AI crawler accessibility** concerns whether a specified automated client can access a resource under applicable technical and policy controls. Access is not indexing, retrieval or citation.
- **Content quality, provenance, authority and external corroboration** may affect the information available to systems, but their operation and weight are product- and task-specific.
- **Structured data** can expose explicit information for documented consumers. Valid markup alone does not establish use by a particular AI system.

## GEO audits and visibility measures

A GEO audit is a provider- and method-specific assessment. Before interpreting its score, identify the audit provider and version, date, pages or domain evaluated, prompts and systems sampled, scale and direction, category definitions and weights, data sources, and whether it observes access, mentions, answers, citations, technical signals or some combination. Repeatability depends on stable sampling and method; a score is not a direct measurement of every external system's visibility.

An audit's “content-to-noise” indicator must not be equated with the project's extraction measure unless both operational definitions, units, denominator and evaluated representation match. An audit score is not evidence that DOM noise caused a result or that changing HTML will change generative visibility.

Google Search Central's documentation is one bounded example of a provider statement: it describes AI Overviews and AI Mode using Search index results, possible related searches, grounding and links to pages that support response information. Its controls documentation distinguishes Search generative-AI controls, Google-Extended and snippet/indexing controls. These descriptions apply to the documented Google products and date, not every Gemini query or other provider.

## What a website can and cannot establish

Architecture can change a supplied page response, representation or embedded data. It cannot alone establish that an external system discovers the URL, selects it, retains a given passage, retrieves it for a query, recommends a product, or cites it. Some systems instead receive feeds, APIs, connectors or records from indexes and aggregators. For any visibility study, trace the specified acquisition route where possible and label unknown steps.

Keep outcomes separate:

`access → extraction/representation → indexing or storage → retrieval → answer/recommendation → source attribution`

This is a measurement checklist, not a mandatory pipeline. A study may observe only one stage. A citation may exist without proving support for every answer claim; evaluate claim-level support separately.

## Research status and limits

No universal GEO hypothesis is registered here. Existing H-001–H-006 concern bounded architecture, extraction, rendering, structured-data and local retrieval questions; they do not establish general AI visibility or commercial-provider outcomes. The reported Swiss Life GEO audit score of 13 in [EXP-006](/en/05-experiments/exp-005/) remains unverified background, not a baseline, result or evidence about DOM noise.

A future GEO study would need a named product and feature, acquisition path, query and page sample, observation dates, audit or scoring method, repeated-sampling plan and outcome definition. If it asks whether architecture changes a GEO score, first establish what the score measures. If it asks whether extraction improvements alter external citations, directly observe that system and separate acquisition, retrieval, answer quality and attribution. Until such a design and evidence exist, no GEO-specific intervention or visibility recommendation is approved.

## Sources and their scope

Sources checked 2026-12-10:

- **Official Google Search Central provider documentation:** [Attribution and factuality](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) describes source selection and attribution for Google's Search AI features. This is a provider statement, not an independent experiment.
- **Official Google Search Central provider documentation:** [Generative AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) documents specific Google controls and notes that not all discovered or crawled content is indexed or used. It is product-scoped and can change.
- **Official Gemini platform documentation:** [Grounding with Google Search](https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search) documents an API/platform grounding capability; it is not a complete description of Gemini consumer products.
- The [project glossary](/en/13-reference/glossary/) supplies working definitions for GEO, AEO, grounding and source attribution. Definitions are terminology, not evidence of effect.

## Research connections

- The broad [H-001](/en/04-hypotheses/h-001/) and [EXP-001](/en/05-experiments/exp-001/) address local composite HTML, extraction and comprehension; neither tests commercial-provider visibility. [H-002](/en/04-hypotheses/h-002-semantic-html/) and [EXP-002](/en/05-experiments/exp-002-entity-relationships/) focus on product–attribute association. H-003 remains deferred, H-007 remains consolidated into H-006, and H-004–H-006 retain their rendering, structured-data and local retrieval scopes.
- The reported score of 13 is documented only as unverified observational motivation in [EXP-006](/en/05-experiments/exp-005/). No GEO result is in the [evidence matrix](/en/06-evidence/matrix/); current [guidelines](/en/07-guidelines/) remain provisional and do not recommend a GEO intervention.
- The [research methodology](/en/01-foundation/methodology/) requires scoped sources, reproducible observations and stage-specific inference. The [system landscape](/en/knowledge/system-landscape/) maps potential acquisition routes; no new hypothesis or experiment is warranted until a system, route and measurable outcome are specified.

Continue to the [external system landscape](/en/knowledge/system-landscape/), [research questions](/en/01-foundation/questions/) and [evidence policy](/en/07-guidelines/).
