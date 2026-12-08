---
title: Technische Notizen
description: Freie Notizen zu Tools, Standards, Parsing und technischem Verhalten.
---

Diese Seite dient als Index. Sobald Tools, Standards oder Systemverhalten untersucht werden, datierte Markdown-Notizen in `03-notes/technical/` ergänzen.

Jede Notiz enthält:

- Datum, Thema und stabile Quellen- oder Dokumentations-URL.
- Exakte Version, Konfiguration, Umgebung und gegebenenfalls Reproduktionsschritte.
- Direkte Beobachtung getrennt von Interpretation oder Verallgemeinerung.
- Bekannte Einschränkungen und nächsten Validierungsschritt.

In diesem Arbeitsbereich wurden noch keine systemspezifischen technischen Aussagen validiert.

## 2026-12-03 — Einordnung eines vorgeschlagenen HTML-Extraktionsbenchmarks

**Quelle:** Vom Nutzer bereitgestelltes Transkript einer [geteilten ChatGPT-Konversation](https://chatgpt.com/share/6b1123e8-3c50-83eb-aac3-4cd2176fd7ea). Die geteilte Seite lieferte in dieser Umgebung nur eine Landingpage; diese Einordnung basiert auf dem direkt bereitgestellten Transkript. Es handelt sich um einen KI-generierten Vorschlag, nicht um Primärevidenz oder einen durchgeführten Benchmark. Beispielprozente und erwartete Ergebnisse sind keine Projektergebnisse.

### Kernvorschlag und Einordnung

Die Konversation schlägt vor, inhaltsgleiche Legacy- und moderne Implementierungen anhand von HTML-/DOM-Komplexität, Extraktion, Strukturerhalt, Token-Overhead, Crawler-Aktivität sowie nachgelagerten Antworten oder Zitierungen zu vergleichen. Extraktionsqualität, HTML-Effizienz und KI-Retrieval sollen getrennt statt als gemeinsamer Score berichtet werden.

[EXP-005](/de/05-experiments/exp-005/) enthält bereits den relevanten Ein-Seiten-Vergleich gebündelter Architekturänderungen. Sein primärer Umfang endet bei Extraktion und Dokumentrepräsentation; Retrieval, Antwortqualität, Zitierungen und KI-Sichtbarkeit werden nicht gemessen. Die Annahme des Transkripts, dass bereits zwei statische, inhaltsgleiche Websites existieren, ist hier **nicht verifiziert**. Seitenauswahl, Berechtigungen, Rekonstruktion, Inhaltsparität, Tools und Durchführung stehen gemäß bestehendem Protokoll aus.

### Bewertung der vorgeschlagenen Messungen

| Vorschlag                                       | Einordnung und mögliche Verwendung                                                                                                                                                                                                                                                                                                                                           |
| ----------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| HTML-Größe, Elemente, Tiefe und Klassen         | Nützliche deskriptive Kandidaten. Vorab festlegen, ob Antwort-Bytes oder serialisierte Bytes gemeint sind, sowie Kompression, Kodierung und Snapshot. Elemente und andere Knoten getrennt zählen und Wurzel-/Tiefenkonvention angeben. Klassenzahlen belegen nicht, dass BEM oder Utility-CSS der Extraktion schaden. EXP-005 definiert bereits Elementzahlen und Tiefe.     |
| Wrapper-Anteil und Klassendichte                | Nur Metrikkandidaten: Zähler, Nenner, Baumbereich, wiederholte gegenüber unterschiedlichen Klassen und Umgang mit Nenner null festlegen. Textlose Elemente können Layout, Barrierefreiheit oder Verhalten unterstützen und sind nicht automatisch unnötige Wrapper. Für die Behauptung, ein Wrapper sei entfernbar, gilt die Prüfungsrubrik von EXP-005.                     |
| Extraktions-Precision, Recall und F1            | Die in EXP-005 festgelegte Annotation primärer, kontextabhängiger, Boilerplate- und unbekannter Inhalte sowie die Zuordnung einzelner Vorkommen beibehalten. Token- und Blockmaße, Nenner und Toolfehler getrennt berichten. Die Beispielzahlen im Transkript sind hypothetisch, kein Beleg für einen Architekturvorteil.                                                    |
| Überschriften-, Listen- und Tabellenbeziehungen | Gegen annotierte Referenzbeziehungen prüfen und jede Metrik mit eigenem Nenner berichten. Eine generierte Antwort oder ein kombinierter „Semantic Extraction Score“ ist für EXP-005 nicht erforderlich; eine abgeflachte Tabelle belegt keinen Erhalt der Kopfzellen-Zuordnungen.                                                                                            |
| HTML-Tokens und Content/Noise                   | Optionale explorative Messung, kein festgelegtes primäres Ergebnis. Rohes HTML, Extraktionsausgabe und annotierte Body-Texteinheiten getrennt halten. Tokenizer und Version, Kodierung, Eingabebytes/-text, Kategoriegrenzen und Nenner vor dem Vergleich definieren. Markup kann nützliche Struktur enthalten; rechtliche und ergänzende Texte können kontextabhängig sein. |

Die Whitespace-getrennten Tokenvorkommen in EXP-005 dienen der Extraktionszuordnung und sind **keine** LLM-Subword-Tokens. Eine spätere Modelltoken-Schätzung benötigt einen eigenen festgelegten Tokenizer und darf nicht als tatsächliche Verarbeitung, Abrechnung oder Kontextnutzung eines Anbieters ausgegeben werden. Getrennt tokenisierte Teile müssen nicht dieselbe Summe wie das gesamte HTML ergeben; Rohwert minus Content oder eine Content/Noise-Ratio ist nur mit expliziter, reproduzierbarer Aufteilung und festgelegtem Zählverfahren sinnvoll. Rohwerte und Unsicherheit statt eines erfundenen kombinierten Effizienzscores berichten.

### Pipelines und kausale Grenzen

- [Playwright](https://playwright.dev/docs/intro) automatisiert Browser und Erfassung, ist aber kein Hauptinhaltsextraktor. Erste Antwort, gerenderten DOM und Extraktionsausgabe trennen; soweit unterstützt für den Vergleich denselben eingefrorenen Snapshot verwenden.
- [Trafilatura](https://trafilatura.readthedocs.io/en/latest/corefunctions.html) dokumentiert Extraktion aus übergebenem HTML und konfigurierbare Ausgabe. [Mozilla Readability](https://github.com/mozilla/readability) ist ein **optionaler weiterer Kandidat**, kein freigegebener Ersatz und keine zusätzliche Pflicht. Eine Parser-/Klartext-Baseline ist von einem Hauptinhaltsextraktor zu unterscheiden. Vor Aufnahme eines Tools Offline-Eingabe, Ausgabeformate, Optionen, Versionen, Lizenz und Pilot mit synthetischem Fixture prüfen. Tools und Fehler weiterhin getrennt ausweisen.
- Der Legacy-Modern-Vergleich verändert mehrere Faktoren gleichzeitig. Einen beobachteten Unterschied nicht einzeln Wrapperzahl, Tiefe, Klassen, CSS oder Semantik zuschreiben. Ein späterer abgeglichener Vergleich kann jeweils einen Faktor ändern; Tiefe und Wrapperzahl können gekoppelt sein, CSS/Sichtbarkeit und Baumform müssen geprüft werden. [EXP-001](/de/05-experiments/exp-001/) vergleicht nun zusammengesetzte Architekturen und isoliert keinen Effekt semantischer Elemente. Es wird kein numerischer Tiefenschwellenwert vorgegeben.
- Mehrere Extraktoren können toolspezifische Unterschiede sichtbar machen, repräsentieren aber nicht alle KI-Systeme und belegen keine unabhängigen Pipelines: Tools können Algorithmen oder Fallbacks teilen. Eine Seite erlaubt eine deskriptive Fallstudie, keine populationsweite Benchmark-Aussage.

### Getrennte Folgefragen

**Crawler-Zugriff:** Eine separat genehmigte Live-Studie könnte bereinigte Serverlogs, Statuscodes, URLs und Zeitpunkte untersuchen. User-Agent-Strings können gefälscht werden; aktuelle Verifizierungsverfahren und gegebenenfalls IP-Bereiche der Anbieter verwenden. Häufigkeit allein misst weder Inhaltsqualität noch Sichtbarkeit. Die [OpenAI-Crawler-Dokumentation](https://developers.openai.com/api/docs/bots) unterscheidet die Zwecke von OAI-SearchBot und GPTBot, weist aber darauf hin, dass Ergebnisse eines Crawls beiden Zwecken dienen können. Dies ist Anbieterdokumentation, kein Fallstudienbeleg.

**Retrieval und Antworten:** Abfragesätze, Indizes, Domains, Zeitpunkte, Modelle, Bewertung, Wiederholungen und Regeln für Quellenzuordnung benötigen ein separat freigegebenes Design. Domain- und Indexeffekte verzerren Live-A/B-Vergleiche. Lokale HTML-Snapshots können Extraktionseingaben kontrollieren, aber keine öffentliche Indexierung oder Sichtbarkeit testen. Siehe [EXP-004](/de/05-experiments/exp-004/) für vorgeschlagene nachgelagerte Forschung.

**Offene Entscheidungen:** Die Aufnahme von Readability, Modelltoken-Zahlen oder späteren isolierten Vergleichen bleibt offen. Python-Toolchain, Dashboard, Datenbank, benannter Benchmark, kombinierte Scores und Live-Anbietertests aus dem Transkript werden durch diese Notiz nicht übernommen. Die Freigaben für Seite, Client/Recht, Aufbewahrung, Protokoll und Toolchain von EXP-005 bleiben unverändert; für diese Einordnung wurde nichts erfasst oder experimentell durchgeführt.
