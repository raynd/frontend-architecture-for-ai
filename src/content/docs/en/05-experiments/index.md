---
title: Experiments
description: Proposed study designs, shared resources, and result records.
---

**EXP-001 is Active** and being prepared for execution; it has **not been executed**. **EXP-002–EXP-006 are Planned**. No experiment results, interpretations, or conclusions are recorded.

| ID                                                          | Title                                           | Core comparison                                                                                                        | Hypothesis links                     | Status  |
| ----------------------------------------------------------- | ----------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ------- |
| EXP-001                                                     | Legacy vs. Modern HTML Architecture             | Six paired local pages; composite architecture, extraction, structure/entity preservation and controlled comprehension | H-001; H-003 related, not isolated   | Active  |
| [EXP-002](/en/05-experiments/exp-002-entity-relationships/) | Semantic HTML and entity relationships          | Semantic markup × product grouping; structured-data extension and downstream RAG                                       | H-002                                | Planned |
| EXP-003                                                     | Rendering Strategy                              | CSR, SSR, SSG                                                                                                          | H-004                                | Planned |
| EXP-004                                                     | Structured Data                                 | Visible HTML and JSON-LD variants                                                                                      | H-005                                | Planned |
| EXP-005                                                     | Content Architecture                            | Source structure, then retrieval under frozen downstream settings                                                      | H-006, H-007                         | Planned |
| EXP-006                                                     | Legacy vs. Modern Content Extraction Case Study | One approved Swiss Life page; composite comparison, extraction and structure only                                      | H-001, H-003 (related; not isolated) | Planned |

EXP-006 remains a separate one-page, bundled architecture case study; it is not a test of semantic HTML alone. Its source URL, modern reconstruction, and toolchain await researcher/client approval. No page content has been captured and no experiment has been run.

## Shared design records

- [Experimental Design](/en/05-experiments/design/)
- [Test Cases & Test Data](/en/05-experiments/test-cases-data/)
- [Test Environments](/en/05-experiments/environments/)
- [Metrics & Evaluation](/en/05-experiments/metrics/)
- [Pre-run analysis plan](/en/05-experiments/analysis-plan/)
- [Experiment Results](/en/05-experiments/results/)
- [Reproducibility](/en/05-experiments/reproducibility/)

Before data collection, version the protocol and analysis plan, specify the primary outcome, assignment and analysis units, annotation procedure, stopping rule, and handling of missing data. Each experiment must report content parity, controls, tool versions, run dates, raw outputs, deviations, and limitations before it can support a finding.

## Future research toolchain

A local, isolated Python environment and a preliminary structural tool have been prepared for EXP-001; the [harness implementation plan](/en/05-experiments/exp-001/#harness-implementation-plan) records what remains. This is not a completed extraction pipeline or experiment. Tooling for other research stages remains subject to their own requirements and approvals.
