---
title: Frontend Architecture Guidelines
description: Evidence-traceable architecture guidance and provisional research candidates.
---

## Status

This is the planned final deliverable. No architecture guidelines have been approved; a systematic literature review and the project experiments remain incomplete. Topic pages define areas to investigate and may include explicitly unapproved candidate examples.

## Evidence policy

Every eventual recommendation must link to specific findings, study or experiment records, an evidence level and justification, validation method, limitations, and relevant exceptions. Keep scientific support distinct from project observations and plausible design reasoning.

Priorities are **Must**, **Should**, and **Context-dependent**. Assign them only after evaluating evidence, costs, risks, and applicability.

## Recommendation classification

- **Established standards:** A requirement or recommendation grounded in an identified specification, standard or applicable requirement. State its authority, version and scope; standards conformance does not establish an AI-search outcome.
- **Evidence-supported recommendations:** A practical recommendation supported by appraised research findings and empirical validation relevant to the stated system, outcome and conditions. Link the underlying findings and evidence; do not generalize beyond them.
- **Experimental recommendations:** Promising patterns or hypotheses requiring further validation. Label them provisional, identify the rationale and uncertainties, and do not present them as established AI-search effects.

Classification describes the basis for a claim; it is separate from evidence level, priority and approval. A pattern can have a standards-based rationale while its AI-search effect remains experimental. Current topic pages are research areas, not approved `FE-###` records.

Each eventual record should include the recommendation, rationale, scope, implementation examples, supporting evidence, limitations, exceptions, validation method and confidence or maturity. Use the template and retain the evidence policy above; an experimental candidate with incomplete support must not be published as established.

## Guideline areas

1. [Rendering & Crawlability](/en/07-guidelines/rendering/)
2. [Semantic HTML & DOM](/en/07-guidelines/semantics-dom/)
3. [Content Architecture](/en/07-guidelines/content-architecture/)
4. [Structured Data](/en/07-guidelines/structured-data/)
5. [Entity Architecture](/en/07-guidelines/entities/)
6. [Accessibility](/en/07-guidelines/accessibility/)
7. [Performance & Technical Quality](/en/07-guidelines/performance/)
8. [AI Readability & Extractability](/en/07-guidelines/extractability/)
9. [Validation & Testing](/en/07-guidelines/validation/)

## Guideline template

Use the [structured Markdoc template](/en/07-guidelines/templates/guideline/) for each `FE-###` guideline record.
