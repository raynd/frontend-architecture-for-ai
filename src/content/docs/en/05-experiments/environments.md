---
title: Test Environments
description: Record rendering, crawler, retrieval, and analysis environments.
---

No environment is approved for a comparative experiment run. EXP-001 has a preliminary local Python/browser preparation environment and a structural tool; its setup and portability limitations are documented in [EXP-001](/en/05-experiments/exp-001/). This preparation is not an executed experiment. Record the following for every run:

| Environment detail                                           | Record |
| ------------------------------------------------------------ | ------ |
| Experiment and run ID                                        |        |
| Date, time, and locale                                       |        |
| Fixture URL or artifact version                              |        |
| Browser/client and version                                   |        |
| Crawler/parser/system and version or disclosed configuration |        |
| Network, cache, JavaScript, and wait conditions              |        |
| Retrieval/index/chunking configuration where available       |        |
| Operating system and relevant dependencies                   |        |
| Access, rate-limit, and terms constraints                    |        |

If a provider does not expose a version or internal setting, say so and record the observable request and date rather than guessing.
