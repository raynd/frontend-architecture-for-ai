---
title: Forschungsmethodik
description: Methoden für Literaturauswertung und empirische Untersuchungen.
---

## Evidenzbasierte Literaturauswertung

Für dieses interdisziplinäre Thema ein transparentes Scoping-Review-Verfahren verwenden. Es nicht als systematisches Review bezeichnen, sofern Protokoll, Suchabdeckung, Screening und Berichterstattung diesen Standard nicht erfüllen. Das Suchprotokoll vor dem formalen Screening einfrieren und versionieren. Datenbank oder Quellenindex, exakte Anfrage, durchsuchte Felder, Datum, Einschränkungen, Exportformat und Trefferzahl im [Suchprotokoll zur Literaturrecherche](/de/01-foundation/literature-search/) festhalten.

Datensätze deduplizieren, Screening-Protokoll mit Ein-/Ausschlussgründen führen und Volltextverfügbarkeit dokumentieren. Wenn möglich, eine zweite Person eine Stichprobe unabhängig screenen lassen; Abweichungen ausdrücklich klären und bei Einzelprüfung als solche berichten. Für jede aufgenommene Quelle vollständige bibliografische Angaben, Publikationsstatus, Forschungsfrage, Studiendesign, Stichprobe, System und Datum, Messgrößen, von den Autorinnen und Autoren berichtete Ergebnisse, Einschränkungen und Relevanz erfassen. Zitate, Paraphrasen und eigene Interpretation trennen. Aussagen nur mit überprüfbarer Quelle aufnehmen.

Quellenqualität und Anwendbarkeit anhand designspezifischer Kriterien beurteilen. Publikationsort und Zitierzahl allein sind keine Qualitätsbewertung. Studien nur dann als unabhängig behandeln, wenn Daten, System oder Analyse nicht wesentlich gemeinsam genutzt werden. Null- und widersprüchliche Evidenz erhalten.

## Empirische Evaluation

Web Scraping ist in diesem Projekt ein praktischer Oberbegriff für die automatisierte Sammlung und Verarbeitung von Website-Informationen. Discovery/Crawling, einzelner Abruf, HTML-Parsing, Inhaltsextraktion und semantische Informationsextraktion sind getrennte Tätigkeiten; ein Scraper kann nur einige davon nutzen. KI-Verständnis wird separat nachgelagert bewertet. Suchmaschinen- und KI-Agentenabläufe können zusätzlich Indexierung, Retrieval und Schlussfolgern umfassen und müssen keiner Scraper-Reihenfolge folgen. Siehe das [Glossar](/de/13-reference/glossary/#web-scraping).

Den Kausalpfad explizit modellieren: Frontend-Intervention → ausgelieferte Antwort → gerendertes DOM → Extraktion/Parsing → Segmentierung/Chunking → Retrieval → generierte Antwort → Zitierung. Dokumentieren, welche Übergänge direkt beobachtet werden. Eine Änderung der nachgelagerten Antwort lässt nicht erkennen, welche verborgene Stufe sich verändert hat.

Für Kausalaussagen gleichwertige Inhalte unter einer vorab festgelegten Intervention vergleichen und jeweils einen Faktor variieren, sofern kein faktorielles Design begründet ist. Reihenfolge der Durchläufe randomisieren und Vergleiche nach Inhalt/Query und Zeit blocken, wenn möglich. Seiten, Queries, Wiederholungen und Bewertende können gruppierte Beobachtungen sein; korrelierte Ausgaben nicht als unabhängige Stichproben zählen. Kontrollierte, lokal beobachtbare Pipelines von Black-Box-externen Diensten trennen. Rohdaten, Umgebungsinformationen, Laufzeitpunkte und Tool-Versionen erfassen.

Vor bestätigenden Durchläufen ein versioniertes Protokoll mit Analyseplan festlegen: Zielgröße (Estimand), primäres Ergebnis, Analyseeinheit, Stichprobe, Ausschlussregeln, Annotation, Unsicherheit, fehlende Daten, Mehrfachtests und Abbruchregel. Einen Pilotversuch zur Machbarkeit und Varianzschätzung verwenden, bevor die Stichprobengröße begründet wird. Stichprobe oder Schwellenwerte nicht nach Sichtung bevorzugter Ergebnisse wählen. Die [Analyseplanung für Experimente](/de/05-experiments/analysis-plan/) enthält eine Checkliste.

## Synthese

Die Evidenzqualität anhand der konkreten Quelle und Methodik beurteilen: Verzerrungsrisiko, Unabhängigkeit, Replikation, Präzision, Störfaktoren und Übertragbarkeit berücksichtigen. Evidenz-Level nicht durch Abzählen von Papers berechnen. Jede Erkenntnis mit konkreter Quellenstelle oder Experiment-Artefakt, Ergebnisstufe und Einschränkungen verknüpfen; Empfehlungen mit den sie stützenden Erkenntnissen verknüpfen. Wenn möglich Effektrichtung und -größe samt Unsicherheit sowie Null-, gemischte und widersprüchliche Ergebnisse berichten. Explorative und bestätigende Analysen getrennt ausweisen.

## Forschungsethik und Integrität

Nutzungsbedingungen und Rate-Limits beachten; unnötige personenbezogene Daten nicht erheben. Herkunft, Lizenzen und Versionshistorie von Datensätzen und Ausgaben dokumentieren. Protokollabweichungen vor der Interpretation betroffener Ergebnisse protokollieren. Fehlgeschlagene Läufe und Ausschlüsse berichten und explorative Beobachtungen nicht als bestätigende Evidenz darstellen.
