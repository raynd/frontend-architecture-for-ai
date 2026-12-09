---
title: Forschungslücken
description: Fragen, die durch die bisher verfügbare Evidenz nicht beantwortet sind.
---

Dieses Verzeichnis ist eine vorläufige Forschungsagenda, keine systematische Übersicht oder Evidenz für Effekte. Die Priorität beschreibt Nutzen und Abhängigkeiten im Projekt, nicht wissenschaftliche Gewissheit. Die gezielten Quellenbewertungen ersetzen keine abgeschlossene systematische Literaturrecherche.

## Zu prüfende anfängliche Lücken

- Ob ausschließlich frontendbezogene Änderungen über unabhängige Extraktions- und Retrieval-Pipelines messbare Effekte haben.
- Wie die DOM-Struktur in realen Parsing- und Chunking-Schritten erhalten oder verändert wird.
- Ob strukturierte Daten einen zusätzlichen Nutzen bieten, wenn Fakten sichtbar und gleichwertig vorliegen.
- Wie sich Rendering-Verhalten je nach Crawler und Testzeitpunkt unterscheidet.
- Wie Retrieval-Erfolg von Antwortqualität und Zitierbelegkraft getrennt werden kann.
- Wie weit sich kontrollierte/lokale Ergebnisse auf undurchsichtige Produktivsysteme übertragen lassen.

Diese Punkte erst nach Dokumentation der Such- und Auswahlmethodik als bestätigte Lücken einstufen. Jede Lücke mit Fragen und Abdeckung der Literaturrecherche verknüpfen.

## Prioritäten für die Untersuchung

| Priorität | Frage oder methodischer Bedarf                                                                                                                                               | Ausgangspunkte                                                                                                                                  |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| P0        | Zugriff, Extraktion, Retrieval, Generierung und Quellenzuordnung getrennt messen; Artefakte, Einheiten, Labels, Nenner und Unsicherheit festlegen.                           | [Metriken](/de/05-experiments/metrics/), [Analyseplan](/de/05-experiments/analysis-plan/)                                                       |
| P0        | Zweckbezogenen Zugriff, Berechtigungen und Anbieter-/Produktgrenzen dokumentieren, ohne nicht offengelegte Interna anzunehmen.                                               | [Anbieterzugriff](/de/03-notes/ai-search-provider-access/), [Beschaffung](/de/03-notes/crawlers-content-acquisition/)                           |
| P0        | Quell-HTML, gerendertes DOM, Parser-Ausgabe, normalisierten Text und Chunk-Grenzen verfolgen; Zwischenrepräsentationen archivieren.                                          | [HTML-Verarbeitung](/de/02-literature/html-content-processing/), [EXP-001](/de/05-experiments/exp-001/), [EXP-005](/de/05-experiments/exp-004/) |
| P0        | Das Suchprotokoll durchführen und direkte, indirekte und widersprüchliche Evidenz für jede eingegrenzte Aussage bewerten.                                                    | [Literatursuche](/de/01-foundation/literature-search/), [Paper-Notizen](/de/03-notes/paper-notes/), [Evidenzmatrix](/de/06-evidence/matrix/)    |
| P1        | Anfrageverarbeitung, Retrieval, Ranking, Grounding und Zitate nach dokumentiertem Produkt und Datum klären.                                                                  | [KI-Systeme](/de/knowledge/ai-systems/), [RAG-Literatur](/de/02-literature/rag-retrieval/)                                                      |
| P1        | Chunking, Indexe und Retrieval anhand festgelegter Korpora, Queries, Relevanzurteile und unveränderter Baselines untersuchen.                                                | [HTML und Text](/de/02-literature/html-vs-plain-text/), [EXP-005](/de/05-experiments/exp-004/)                                                  |
| P1        | Initiale Antworten und gerendertes DOM bei Auslieferungsstrategien und festgelegten Clients vergleichen, nicht nur SSR-/SSG-/CSR-Bezeichnungen.                              | [Rendering-Literatur](/de/02-literature/rendering-crawling/), [EXP-003](/de/05-experiments/exp-002/)                                            |
| P1        | Inhalts-, Semantik- und DOM-Faktoren mit gleichwertigen Fakten und kontrollierten Kontrasten trennen. Der gebündelte Vergleich in EXP-006 isoliert keine einzelnen Faktoren. | [Semantik-Literatur](/de/02-literature/semantics-dom/), [EXP-001](/de/05-experiments/exp-001/), [EXP-006](/de/05-experiments/exp-005/)          |
| P1        | Antwortkorrektheit, Belegbarkeit einzelner Aussagen durch Quellen und Zitierergebnisse getrennt bewerten; Stichprobe und Zuverlässigkeit der Urteile berichten.              | [Evaluationsliteratur](/de/02-literature/evaluation/), [Metriken](/de/05-experiments/metrics/)                                                  |
| P1        | Format strukturierter Daten von zusätzlichen Informationen trennen und die Nutzung durch einen festgelegten Konsumenten untersuchen.                                         | [Literatur zu strukturierten Daten](/de/02-literature/structured-data/), [EXP-004](/de/05-experiments/exp-003/)                                 |
| P2        | Barrierefreiheit, Performance, Sicherheit, Vertrauen, Kanonisierung, Mehrsprachigkeit und Wartbarkeit unabhängig von ungeprüften GEO-Effekten untersuchen.                   | [Website-Architektur](/de/knowledge/website-architecture/), [Leitlinienbereiche](/de/07-guidelines/)                                            |
| P2        | Referenzarchitekturen und Abwägungen nur entwickeln, wenn eingegrenzte Evidenz und Validierung sie tragen.                                                                   | [Leitlinien](/de/07-guidelines/), [Evidenzmatrix](/de/06-evidence/matrix/)                                                                      |

## Mögliche Fragen zur Prüfung

Dies sind mögliche Präzisierungen, keine neuen kanonischen Forschungsfrage-IDs:

1. Welche Artefakte der initialen Antwort, Browserdarstellung und Extraktion sind bei einem festgelegten Client und Zugriffsregeln verfügbar?
2. Welche Inhalts- und Strukturunterschiede bleiben bei einem benannten Parser und Chunker erhalten, und wie beeinflussen sie das Retrieval unter festen Bedingungen?
3. Wenn Fakten in sichtbarem Text und strukturierten Daten gleichwertig vorliegen, welcher dokumentierte Konsument nutzt welche Repräsentation?
4. Wie variieren Quellenauswahl, Quellenzuordnung und Belegbarkeit von Aussagen bei benannten Produkten, Zeitpunkten und wiederholten Prompts?
5. Welche Entscheidungen zu Barrierefreiheit, Auslieferung und Inhalt haben eine eigenständige normenbasierte Begründung, und welche vermuteten Retrieval-Vorteile müssen noch geprüft werden?

## Grenzen von Durchführbarkeit und Evidenz

Die drei gezielten Bewertungen und zwei aussagenspezifischen C-Einstufungen validieren keine Frontend-Eingriffe. Veröffentlichte Modellergebnisse, Anbieteraussagen, Spezifikationen und Projektbeobachtungen benötigen getrennte Bewertungen. EXP-001–005 bleiben vorgeschlagen; Projektergebnisse liegen nicht vor. Tools, Stichproben, Urteile, Unsicherheitspläne und Berechtigungen müssen vor der Datenerhebung festgelegt werden. Für EXP-006 wurde keine Quellseite ausgewählt oder erfasst; eine Genehmigung ist erforderlich. Themenseiten oder Forschungsfragen nur ergänzen, wenn substanzielle Inhalte und ein geprüfter Umfang dies rechtfertigen.
