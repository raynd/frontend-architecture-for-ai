---
title: Beschaffung, Verarbeitung und Evaluation
description: Mögliche Transformationen von Informationen verfolgen und jede Stufe getrennt bewerten.
---

Inhalte können über Entdeckung und Crawling, nutzerinitiierte Abrufe, eine API oder eine autorisierte Quelle in ein Informationssystem gelangen. Diese Wege unterliegen unterschiedlichen Regeln; nicht jedes System crawlt, rendert JavaScript oder speichert dieselben Artefakte. Siehe [Crawler und Inhaltsbeschaffung](/de/03-notes/crawlers-content-acquisition/) und den datierten [Anbietervergleich](/de/03-notes/ai-search-provider-access/).

Die [Systemlandschaft](/de/knowledge/system-landscape/) ordnet auch Produkt-Feeds, Partner-APIs, Aggregatoren und interne Konnektoren ein. Bei Eingabe über einen Feed oder bestehenden Index kann das öffentliche Seiten-DOM im beobachteten Verarbeitungsweg eine geringe oder keine direkte Rolle spielen.

## Mögliche Transformationen

Als konzeptionelle Prüfliste kann gelten: `Entdeckung → Beschaffung → Rendering → Parsing → Inhaltsextraktion → Informations-/Entitätsextraktion → Normalisierung → Indexierung oder Speicherung → Segmentierung/Chunking → Retrieval → Antwort, Empfehlung, Vergleich oder Zitierung`. Dies ist keine universelle Abfolge: Stufen können entfallen, anders angeordnet, kombiniert oder verborgen sein.

Bei einer Webantwort sind Quell-HTML, browsergerendertes DOM, Parser-Ausgabe, extrahierter oder normalisierter Text sowie mögliche Chunks oder Indexeinträge zu unterscheiden. Ein System kann aufgabenirrelevantes Material entfernen, ausgewählte Struktur erhalten oder abflachen. [HTML-Inhaltsverarbeitung](/de/02-literature/html-content-processing/) erläutert diese Stufen; [HTML und Klartext](/de/02-literature/html-vs-plain-text/) behandelt Repräsentationen. Die [Paper-Bewertungen](/de/03-notes/paper-notes/) dokumentieren die jeweiligen Untersuchungsbedingungen und Grenzen.

Dies ist eine konzeptionelle Übersicht, keine Aussage, dass ein bestimmter Anbieter denselben Parser, Chunker, Index oder Seitensnapshot verwendet. Eine Website kontrolliert einige Eingaben und Auslieferungsentscheidungen, nicht die externe Repräsentation.

Der [Experimententwurf zur Mehrfachrepräsentation](/de/03-notes/research-projects/multi-representation/experiment-design/) schlägt getrennte Tests für Erzeugungsquelle und Formatverfügbarkeit vor; er wurde nicht durchgeführt.

## Ergebnisse auf ihrer jeweiligen Stufe messen

| Stufe                        | Beispielfrage                                                                    | Grenze                                                                                                                             |
| ---------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Zugriff                      | War die beabsichtigte Antwort für den angegebenen Client verfügbar?              | Verfügbarkeit ist keine Indexierung.                                                                                               |
| Extraktion                   | Hat eine benannte Pipeline Zielfakten und Kontext erhalten?                      | Precision, Recall und Aufgabenrelevanz benötigen explizite Referenzen und Nenner; extrahierter Text wird nicht zwingend abgerufen. |
| Retrieval                    | Wurden als relevant bewertete Einheiten für ein festgelegtes Query-Set gefunden? | Ein lokaler Index repräsentiert nicht alle Anbieter.                                                                               |
| Antwort und Quellenzuordnung | Sind Antwortaussagen korrekt und durch zitierte Quellen gestützt?                | Zitierhäufigkeit allein misst weder Belegbarkeit noch Kausalität.                                                                  |

Die gemeinsamen [Metriken](/de/05-experiments/metrics/) und den [Analyseplan](/de/05-experiments/analysis-plan/) verwenden, um Artefakte, Nenner, Vergleiche und Unsicherheit vor einem Lauf festzulegen. [EXP-005](/de/05-experiments/exp-004/) schlägt einen kontrollierten lokalen Verarbeitungs-/Retrieval-Vergleich vor; [EXP-006](/de/05-experiments/exp-005/) eine gebündelte Fallstudie, die einzelne Architekturfaktoren nicht isolieren kann. Keines der Experimente wurde durchgeführt.

## Forschungsbezüge und nächste Themen

[PAPER-001](/de/03-notes/paper-notes/htmlrag/), [PAPER-002](/de/03-notes/paper-notes/simpdom/) und [PAPER-003](/de/03-notes/paper-notes/dom-lm/) bewerten unterschiedliche Repräsentationen und Aufgaben. Die vorgeschlagene [H-006](/de/04-hypotheses/h-005/) enthält die in [H-007](/de/04-hypotheses/h-006/) bewahrte Retrieval-Aussage; EXP-005 bewertet Erhalt und Retrieval getrennt. [Evidenzmatrix](/de/06-evidence/matrix/) und [Erkenntnisse](/de/06-evidence/key-findings/) unterscheiden indirekte Evidenz von Projektergebnissen. Die Bereiche [Extrahierbarkeit](/de/07-guidelines/extractability/) und [Validierung](/de/07-guidelines/validation/) sind Ansatzpunkte für spätere Leitlinien, kein Wirkungsnachweis.

Mögliche spätere Seiten behandeln Beschaffung und Parsing, Extraktion und Normalisierung, Repräsentation und Chunking sowie Retrieval- und Antwortevaluation. Erst erstellen, wenn vorhandene Literatur und Beobachtungen eine eigenständige Synthese tragen.
