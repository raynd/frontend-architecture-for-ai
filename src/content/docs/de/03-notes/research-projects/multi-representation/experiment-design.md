---
title: Experimententwurf zur Mehrfachrepräsentation
description: Entwurf eines kontrollierten Vergleichs CMS- und HTML-basierter Repräsentationen.
---

**Entwurf; nicht präregistriert oder durchgeführt.** Datensatz, Tool, Zugriffserlaubnis, Umgebung und kanonische `EXP-###`-ID stehen nicht fest. Ein späteres formales Protokoll an [EXP-001](/de/05-experiments/exp-001/), [EXP-005](/de/05-experiments/exp-004/) und dem [Analyseplan](/de/05-experiments/analysis-plan/) ausrichten, ohne deren Umfang zu ändern.

## Varianten und identifizierbare Vergleiche

| Variante    | Browser-HTML                                          | Markdown  | Quelle                        |
| ----------- | ----------------------------------------------------- | --------- | ----------------------------- |
| A           | Gleiches semantisches HTML wie B/C                    | Keines    | CMS-basierte Seite            |
| B           | Gleiches semantisches HTML wie A/C                    | Verfügbar | Strukturiertes Inhaltsmodell  |
| C           | Gleiches semantisches HTML wie A/B                    | Verfügbar | Extrahiertes gerendertes HTML |
| D, optional | Gleiche Fakten, absichtlich weniger semantisches HTML | Verfügbar | Strukturiertes Inhaltsmodell  |

Alle Varianten teilen Fakten, Wortlaut, Sprache, Entitäten und Publikationsstatus; außer D auch HTML, bei A/B/C möglichst byteidentisch. Gewollt verlorene Semantik dokumentieren statt perfekte Gleichheit zu behaupten.

**Zwei getrennte Zielgrößen:** (1) B und C bei erzwungenem Markdown-Input und festem Verbraucher vergleichen, um den Effekt der Erzeugungsquelle zu schätzen; (2) A gegen B/C mit vorab festgelegter _Entdeckungs-/Auswahlregel_ vergleichen, um Verfügbarkeit und Auswahl gemeinsam zu schätzen. Letzteres ist kein reiner Formateffekt: Wählt der Verbraucher nie Markdown, können A und B gleich sein. Gleiche Information und gleiche Tokenbudgets separat analysieren. Doppelte Indexkandidaten kontrollieren. D ist explorativ und vermengt Markup mit veränderter Interaktion; für Kompensation ist ein faktorieller, abgestimmter HTML-Vergleich nötig.

## Datensatz und Referenz

Vor Ausführung Genehmigungen für öffentliche oder synthetische Fixtures einholen. Ein vielfältiger versionierter Korpus soll redaktionelle und Produkt-/Entitätsseiten, verschachtelte Listen, einfache und komplexe Tabellen, Bilder mit Alt-Text, mehrere Sprachen und komponierte/dynamische Inhalte enthalten. Negative und unbeantwortbare Fragen sowie überlappende Entitätsnamen ergänzen. Fakten, Links, Abschnittshierarchie, Entitäts-IDs/Attribute/Relationen, kanonische URL, Sprache und erlaubten Publikationsstatus manifestieren; Navigation und Rechtstexte klar abgrenzen.

Goldlabels unabhängig von den Testausgaben durch zwei verblindete Annotierende und Konfliktentscheidung erstellen; Abweichung und Übereinstimmung berichten. Nach Seiten-/Entitätsfamilie statt Chunks aufteilen. Pilotieren, danach Stichprobengröße, kleinsten relevanten Effekt und Power/Präzision anhand der Pilotvarianz vorab festlegen; Pilotergebnisse nicht als Bestätigung behandeln.

## Verfahren

1. Fixtures, Revisionen, Konverter, Extraktoreinstellungen, Client-Fähigkeiten, Lizenzen, Fragen und Goldlabels einfrieren. Inhaltsparität unabhängig prüfen; Abweichungen und zustandsbedingte Ausschlüsse protokollieren.
2. B aus Modell und C aus einem eingefrorenen gerenderten DOM mit benanntem Viewport, Consent-Zustand, JavaScript-/Netzwerkregel und Wartebedingung erzeugen. HTML-Antwort, DOM, Markdown, MIME-Typ, Hashes, Zeitpunkte und Konvertierungslogs archivieren.
3. Benannte Extraktoren auf gewählte Inputs anwenden; Fakten, Struktur und Entitäten vor Retrieval auswerten. Chunking, Embedding oder lexikalischen Retriever, Fragen, Relevanzurteile, Index und k fixieren; Zwischen-Chunks und Quell-/Abschnittszuordnung speichern.
4. Retrieval auf festem Korpus und verblindeten Fragen auswerten; Reihenfolge randomisieren und stochastische Schritte mit angegebenen Seeds wiederholen. Für Antwortqualität Generator, Prompt, Kontextbudget und Zitationsregel konstant halten; Prompts, Antworten und Zitate speichern.
5. Aktualität durch kontrollierte Publikation, Änderung und Depublikation mit überwachten Cache-Ebenen prüfen; Fehler und Retries dokumentieren. Gepaarte Unterschiede pro Seite/Frage mit Cluster-Bootstrap-Konfidenzintervallen, fehlenden Läufen und vorab festgelegter Teilgruppen-/Mehrfachvergleichsregel analysieren. Nullergebnisse und Gegenbeispiele berichten.

## Messgrößen und Grenzen

| Ergebnis  | Definition und Einschränkung                                                                                                                                                                                                                                                                   |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Fakten    | Präzision = korrekte extrahierte Fakten / alle extrahierten Fakten; Recall = wiedergefundene Goldfakten / Goldfakten; F1 ist deren harmonisches Mittel. Zähler und Regeln für Nenner null vorab berichten.                                                                                     |
| Struktur  | Präzision/Recall für annotierte Überschrift→Abschnitt, Listenreihenfolge, Tabellenzelle→Kopf, Metadaten und Linkziele; exakte und teilweise Treffer nach festem Raster. Manche Markdown-Dialekte können nicht jede Relation kodieren.                                                          |
| Entitäten | Präzision/Recall für Entitäten, Attribute und Beziehungen anhand kanonischer IDs und normalisierter Werte; Disambiguierungsfehler und mehrdeutige Treffer separat berichten. Erwähnung ist keine korrekte Beziehung.                                                                           |
| Retrieval | Recall@k = relevante Goldeinheiten in Top k / alle relevanten Einheiten; Precision@k = relevante Ergebnisse / k; MRR = mittlerer Kehrwert des Rangs des ersten relevanten Ergebnisses, sonst null. Chunk-Gold-Zuordnung und Duplikate definieren, unbeantwortbare Fragen separat berichten.    |
| Antworten | Verblindete faktische Belegbarkeit und Vollständigkeit pro Aussage, Zitationspräzision = belegte zitierte Aussagen / zitierte Aussagen, Anteil unbelegter Aussagen = unbelegte / alle Aussagen. Aussagen, Enthaltungen, mehrere Zitate und Nenner definieren; ein Zitat allein ist kein Beleg. |
| Betrieb   | Bytes und Token mit Tokenizer-Version, Erzeugungsdauer, Publikation-bis-Sichtbarkeit, Veralterungs-/Fehlerrate, Cache-Hits/Misses und gemessene Personenstunden. Uhrzeitpunkte und Beobachtungsfenster definieren.                                                                             |

Vor bestätigender Ausführung je ein primäres Extraktions- und Retrieval-Ergebnis festlegen. Ein Ergebnis mit konkretem Parser, Modell, Index oder Pipeline belegt keine Abläufe kommerzieller Anbieter; Einsatzstudien benötigen eigene Genehmigungen und Designs.
