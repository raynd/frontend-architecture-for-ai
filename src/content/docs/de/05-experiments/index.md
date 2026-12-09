---
title: Experimente
description: Vorgeschlagene Versuchsdesigns, gemeinsame Ressourcen und Ergebnisprotokolle.
---

**EXP-001 ist Aktiv** und wird für die Durchführung vorbereitet; es wurde **nicht durchgeführt**. **EXP-002–EXP-006 sind Geplant**. Experimentelle Ergebnisse, Interpretationen und Schlussfolgerungen liegen nicht vor.

| ID                                                          | Titel                                     | Kernvergleich                                                                                                                   | Zugehörige Hypothesen                   | Status  |
| ----------------------------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ------- |
| EXP-001                                                     | Legacy- vs. moderne HTML-Architektur      | Sechs gepaarte lokale Seiten; zusammengesetzte Architektur, Extraktion, Struktur-/Entitätserhalt und kontrolliertes Verständnis | H-001; H-003 verwandt, nicht isoliert   | Aktiv   |
| [EXP-002](/de/05-experiments/exp-002-entity-relationships/) | Semantisches HTML und Entitätsbeziehungen | Semantisches Markup × Produktgruppierung und nachgelagertes RAG                                                                 | H-002                                   | Geplant |
| EXP-003                                                     | Rendering-Strategie                       | CSR, SSR, SSG                                                                                                                   | H-004                                   | Geplant |
| EXP-004                                                     | Strukturierte Daten                       | Sichtbares HTML und JSON-LD-Varianten                                                                                           | H-005                                   | Geplant |
| EXP-005                                                     | Content-Architektur                       | Quellstruktur, anschließend Retrieval mit eingefrorenen nachgelagerten Einstellungen                                            | H-006; H-007 zusammengeführt            | Geplant |
| EXP-006                                                     | Legacy vs. moderne Content-Extraktion     | Eine freizugebende Swiss-Life-Seite; zusammengesetzter Vergleich, nur Extraktion und Struktur                                   | H-001, H-003 (verwandt; nicht isoliert) | Geplant |

Die Forschungspriorität ist EXP-001 → EXP-002 → EXP-003 → EXP-004 → EXP-005, bedingt gefolgt von EXP-006; dies ist keine zwingende Verarbeitungspipeline. EXP-006 ist eine gebündelte Ein-Seiten-Fallstudie nach Prüfung der Erfahrungen aus EXP-001, der Parität, Werkzeuge und Einschränkungen; sie testet nicht allein semantisches HTML und ist nicht automatisch eine unabhängige Replikation. Quell-URL, moderne Rekonstruktion und Toolchain benötigen noch Freigaben durch Forschende/Client. Für EXP-006 wurden keine Seiteninhalte erfasst und kein Experiment wurde durchgeführt.

## Gemeinsame Design-Dokumente

- [Versuchsdesign](/de/05-experiments/design/)
- [Testfälle und Testdaten](/de/05-experiments/test-cases-data/)
- [Testumgebungen](/de/05-experiments/environments/)
- [Metriken und Evaluation](/de/05-experiments/metrics/)
- [Analyseplan vor Datenerhebung](/de/05-experiments/analysis-plan/)
- [Experiment-Ergebnisse](/de/05-experiments/results/)
- [Reproduzierbarkeit](/de/05-experiments/reproducibility/)

Vor der Datenerhebung Protokoll und Analyseplan versionieren sowie primären Endpunkt, Zuweisungs- und Analyseeinheiten, Annotationsverfahren, Abbruchregel und Umgang mit fehlenden Daten festlegen. Vor der Verwendung für Erkenntnisse muss die Experimentdokumentation Inhaltsparität, Kontrollen, Tool-Versionen, Laufzeitpunkte, Rohdaten, Abweichungen und Einschränkungen enthalten.

## Zukünftige Toolchain

Für EXP-001 wurden lokal eine isolierte Python-Umgebung und ein vorläufiges Werkzeug zur Strukturmessung vorbereitet; der [Implementierungsplan für den Versuchs-Harness](/de/05-experiments/exp-001/#implementierungsplan-für-den-versuchs-harness) beschreibt die ausstehenden Arbeiten. Dies ist weder eine vollständige Extraktionspipeline noch ein durchgeführtes Experiment. Werkzeuge für andere Forschungsstufen bleiben von deren eigenen Anforderungen und Freigaben abhängig.
