---
title: Crawler und Inhaltsbeschaffung
description: Forschungsnotiz zur Trennung von Discovery, Suchindexierung, Modelltraining, Live-Retrieval und verbundenen Quellen.
---

## Status der Notiz

**2026-11-04 — dokumentationsbasierte konzeptionelle Notiz.** Kein Crawlerexperiment und keine verifizierte Beschreibung privater Anbieterimplementierungen. Der [Anbietervergleich](/de/03-notes/ai-search-provider-access/) enthält datierte, produktspezifische Quellen.

## 2026-12-03 — Systemarchitektur und Wege in KI-Antworten

**Herkunft:** Diese Erweiterung bewertet einen KI-generierten Architekturvorschlag, den die forschende Person am 2026-12-03 eingefügt hat. Für dieses Transkript wurde keine Freigabe-URL angegeben. Es ist eine Ideenquelle, kein Beleg für interne Anbieterarchitekturen. Die unten und im Anbietervergleich verlinkten offiziellen Quellen wurden separat geprüft; konzeptionelle Diagramme bleiben Projektmodelle, keine verifizierten Anbieterimplementierungen.

### Drei Lebenszyklen statt einer universellen Pipeline

Beschaffung und Aufbereitung, anfragebezogenes Retrieval sowie Antwortgenerierung trennen. Training ist ein eigener Weg: In Modellparametern gelernte Informationen sind keine durchsuchbare Kopie einer Website; eine Website-Aktualisierung ändert diese Parameter nicht automatisch.

```text
Beschaffung / Aufbereitung (konzeptionelle Alternativen):
Links oder Sitemaps -> Discovery -> erlaubter HTTP-Abruf -> Antwort-HTML
  -> Parsing [und optionales Browser-Rendering] -> Inhaltsrepräsentation
  -> optionale Bereinigung / Deduplizierung / Segmentierung -> Suchspeicher

Anfrage / Antwort (konzeptionelle Alternativen):
Prompt -> Modell ohne externe Tools -> Antwort
Prompt -> optionale Suche / Anfrageumformulierung -> mögliche Quellen
  -> optionaler Neuabruf / Filterung / Reranking -> ausgewählter Kontext
  -> Generierung -> Antwort mit möglichen Quellenlinks
Prompt -> autorisierter Connector / API / bereitgestelltes Dokument -> Kontext
  -> Generierung -> Antwort mit möglichen Quellenlinks

Training (eigener Lebenszyklus):
Erlaubte Sammlung -> Datenauswahl / Training -> Modellparameter
```

Stufen können entfallen, wiederholt, kombiniert oder anders angeordnet werden. Retrieval kann einen vorhandenen Index oder Cache ohne Abruf der aktuellen Seite nutzen; ein direkter URL-Abruf erfordert keine Suche. Zitierungen können während der Generierung oder durch umgebende Software entstehen und belegen keine unabhängige Validierung. Kein Diagramm bedeutet, dass jeder Prompt eine Websuche auslöst.

### Retrieval ist nicht gleich Vektordatenbank

| Verfahren                          | Konzeptionelle Aufgabe                                               | Unzulässige Schlussfolgerung                                                       |
| ---------------------------------- | -------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Lexikalisches Retrieval            | Begriffe abgleichen, oft mit invertiertem Index und Ranking wie BM25 | Nicht zwingend Vektorsuche                                                         |
| Dichtes Retrieval                  | Gelernte Repräsentationen, häufig Embeddings, vergleichen            | Keine separate kommerzielle Vektordatenbank erforderlich                           |
| Hybrides Retrieval                 | Lexikalische und repräsentationsbasierte Signale kombinieren         | Keine universelle Fusions- oder Rankingformel                                      |
| Entitäts-/Graph-Retrieval          | Entitäten auflösen oder explizite Beziehungen durchlaufen            | Schema.org auf einer Seite belegt keinen daraus aufgebauten Anbietergraphen        |
| Retrieval-augmentierte Generierung | Abgerufene externe Informationen für die Generierung bereitstellen   | Schreibt weder Speichertechnologie noch Webcrawler oder universelle Chunkgröße vor |

Als Grundlagenlektüre kombinieren [Lewis et al., _Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks_ (NeurIPS 2020)](https://arxiv.org/abs/2005.11401v4) einen vortrainierten Generator mit einem dichten Wikipedia-Index. Für diese Notiz wurden nur Abstract und bibliografischer Datensatz geprüft; dies ist keine vollständige Paper-Bewertung und kein Beleg für Frontend-Effekte oder interne Abläufe heutiger Assistenten.

### Weitere Wege zur Bereitstellung von Inhalten

„Für eine Anwendung verfügbar“ und „in öffentlichen KI-Suchantworten sichtbar“ sind unterschiedliche Ergebnisse.

| Weg oder Technologie                                                | Funktion und Grenze                                                                                                                                                                                                                                                                                               |
| ------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Öffentliche Seiten, crawlbare Links, XML-Sitemaps                   | Eingaben für Discovery und Zugriff; keine Zusage für Indexierung oder Zitierung                                                                                                                                                                                                                                   |
| Such-APIs                                                           | Können einer Anwendung gerankte Quellen, Snippets oder Text liefern; kein Beleg für Zulieferer eines Consumer-Assistenten                                                                                                                                                                                         |
| Direkte URL-Tools                                                   | Können aktivierte Anwendungen mit einer bestimmten Ressource versorgen; Zugriffsbeschränkungen und unterstützte Formate gelten weiter                                                                                                                                                                             |
| Uploads und berechtigungsgebundene Connectoren                      | Liefern Dokumente gemäß Anwendungs-/Kontoberechtigungen; machen diese nicht zu öffentlichen Suchtreffern                                                                                                                                                                                                          |
| Über Tools angebotene APIs, einschließlich MCP                      | Das [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) standardisiert die Verbindung von Anwendungen mit Daten und Tools. Der Client muss die Integration unterstützen und konfigurieren; ein veröffentlichter MCP-Server listet eine Website nicht automatisch in KI-Antworten |
| Strukturierte Daten und alternative Text-/Markdown-Repräsentationen | Können explizite Felder oder eine andere Dokumentdarstellung anbieten; Unterstützung und tatsächliche Nutzung sind pro Verbraucher zu prüfen. Sie ersetzen keine zugänglichen Seiteninhalte                                                                                                                       |
| llms.txt                                                            | Unten erläuterter Vorschlag für Übersicht und Links; weder Standard für Crawlerberechtigungen noch belegte Sichtbarkeitsintervention                                                                                                                                                                              |

robots.txt, Canonical-URLs, Sitemaps und strukturierte Daten nicht als austauschbare Steuerungen behandeln: Sie betreffen Crawling-Präferenzen, Kanonisierung, Discovery beziehungsweise Repräsentation. Nichts davon ersetzt Autorisierung.

### Konsequenzen für diese Forschung

Das vorgeschlagene Framework eignet sich als Fragenkarte, nicht als neuer Projektname, freigegebener Standard oder Ersatz des bestehenden Forschungslebenszyklus.

- **Verfügbarkeit:** [EXP-003](/de/05-experiments/exp-002/) kann initiale und gerenderte Inhalte unter definierten Clients vergleichen. [Google dokumentiert JavaScript-Rendering](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics); dies belegt keine Rendering-Unterstützung anderer Anbieter. Initiale HTML-Verfügbarkeit ist ein Kandidat für Robustheit, kein garantierter Zitationsvorteil.
- **Extraktion und Beziehungen:** [EXP-001](/de/05-experiments/exp-001/) vergleicht sechs gepaarte lokale Legacy-/Moderne-Seitenbeispiele als zusammengesetzten Architekturkontrast; semantisches Markup oder ein anderes Einzelmerkmal wird nicht isoliert. [EXP-006](/de/05-experiments/exp-005/) bleibt eine separate geplante Ein-Seiten-Fallstudie mit Rekonstruktion. DOM-Struktur, Barrierefreiheit und gemessene Extraktion sind unterschiedliche Ergebnisse. „Mehr semantische Elemente“ ist kein Korrektheitsscore.
- **Strukturierte Fakten und Segmentierung:** [EXP-004](/de/05-experiments/exp-003/) für strukturierte Daten und [EXP-005](/de/05-experiments/exp-004/) für Quellstruktur und nachgelagertes Retrieval nutzen. DOM-Abschnitte müssen nicht zu Anbieter-Chunks werden; Embeddings implizieren keine einzig optimale Formulierung.
- **Content/Noise:** Der vorgeschlagene Anteil relevanter Inhalte an allen extrahierten Inhalten entspricht bei gleichen Einheiten, Zuordnungen und Relevanzdefinitionen der primären Content Density von EXP-006. Er ist weder unabhängige Evidenz noch Anbieterranking-Metrik. Ergänzende, versteckte, rechtliche oder Oberflächeninhalte sind nicht automatisch Noise.
- **Öffentliche Sichtbarkeit:** Ein späterer Anbietervergleich benötigt explizite Produkte, aktivierte Tools, Abfragesätze, Beobachtungszeitraum, Indexierungsbedingungen, Berechtigungen und Annotation der Quellenstützung. Eine Zitierung allein verrät keinen Beschaffungsweg; ihr Fehlen belegt keinen fehlgeschlagenen Crawl.

Diese Notiz ergänzt, startet oder erweitert kein Experiment. Der vorgeschlagene Drei-Varianten-Vergleich vermischt Semantik, Tiefe und Rendering; das aktuelle zusammengesetzte Design von EXP-001 isoliert diese Faktoren nicht, EXP-003 untersucht Rendering separat. Auch die Beispiele mit umgeschriebenen Inhalten verändern Wortlaut und Fakten und sind somit keine inhaltsgleichen experimentellen Fixtures. Keine GEO-/AEO-Guideline wird freigegeben.

## Discovery, Crawling, Indexierung und Ranking

In der Projektterminologie bezeichnet **Web Scraping** die umfassendere automatisierte Sammlung und Verarbeitung von Website-Informationen, nicht dasselbe wie Crawling oder Textextraktion. Ein Scraper kann eine bekannte URL direkt abrufen, URLs über Sitemaps oder verfolgte Links entdecken oder Browser-Rendering und JavaScript-Automatisierung nutzen; nicht jeder Scraper verwendet alle Methoden. Inhaltsextraktion wählt Material aus, während Informationsextraktion Fakten und Beziehungen identifiziert. Suchmaschinen und KI-Agenten können diese Tätigkeiten anders mit Indexierung, Retrieval und Schlussfolgern kombinieren. Siehe das [Glossar](/de/13-reference/glossary/#web-scraping).

Discovery identifiziert mögliche Ressourcen, etwa über Links oder XML-Sitemaps. Crawling ruft Ressourcen ab. Rendering verarbeitet eine Seite und führt gegebenenfalls JavaScript aus. Indexierung analysiert und organisiert Inhalte für späteres Retrieval. Ranking ordnet Kandidaten für eine Anfrage. Keine dieser Stufen garantiert den Abschluss der nächsten.

[Googles Suchdokumentation](https://developers.google.com/search/docs/fundamentals/how-search-works) beschreibt eigene Crawling-, Indexierungs- und Auslieferungsstufen sowie JavaScript-Rendering. Sie belegt nicht, dass jeder KI-Crawler Googles Rendering-Verhalten implementiert. Ebenso zeigt eine erfolgreiche HTTP-Antwort nicht, dass wichtige Inhalte extrahiert, indexiert oder zitiert wurden.

## Fünf Beschaffungszwecke

| Zweck                              | Typische Beobachtung oder Dokumentation                       | Schlussfolgerungsgrenze                                                            |
| ---------------------------------- | ------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Crawling für Suchindexierung       | Ein dokumentierter Suchcrawler ruft URLs für Suche ab         | Besuch belegt weder Indexaufnahme noch Rang                                        |
| Sammlung für Modelltraining        | Anbieter dokumentiert mögliche Trainingsnutzung               | Kein Nachweis einer bestimmten Trainingsaufnahme oder Live-Antwort                 |
| Live-Suche/Retrieval               | Produkt sucht während einer Anfragebearbeitung                | Kann vorhandene Indizes durchsuchen; „live“ bedeutet nicht zwingend neues Crawling |
| Direkter nutzerinitiierter Zugriff | Fetcher greift auf eine angefragte Seite zu                   | Nicht automatisch Hintergrund-Crawling oder Training                               |
| APIs, Uploads, verbundene Quellen  | Inhalte werden über Integration bereitgestellt oder abgerufen | Öffentliche Crawlbarkeit kann irrelevant sein; Berechtigungen bleiben wichtig      |

„AI Crawler“ ist ein unpräziser Sammelbegriff. Agent und dokumentierten Zweck erfassen, statt den Zweck aus dem Anbieternamen abzuleiten.

## Suchindizes und externe APIs

Ein System kann URLs, Snippets oder extrahierten Text von einer Such-API erhalten, statt jede Seite selbst zu entdecken. API-Anfrage, Seitendownload und Passagenretrieval sind getrennte Ereignisse. API-Inhalte können sowohl von aktuellem HTML als auch vom gerenderten DOM abweichen.

OpenAI dokumentiert, dass ChatGPT-Suche teilweise andere Suchanbieter nutzt; Perplexity dokumentiert eine API für gerankte Ergebnisse. Diese Angaben legen nicht sämtliche Indexzusammensetzungen, Ranking-, Parser- oder Routingdetails offen. Die Verfügbarkeit einer API belegt nicht, dass der Consumer-Assistent des Anbieters intern dieselbe API verwendet.

## Verbundene Quellen und Zugriffsregeln

Verbundene Dienste können private Dokumente oder Nachrichten entsprechend Konto- und Workspace-Berechtigungen liefern. [OpenAIs Dokumentation verbundener Apps](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt) ist ein konkretes Beispiel. Zugriff über eine autorisierte Integration ist nicht mit anonymem Web-Crawling gleichzusetzen; ihre Regeln gelten nicht automatisch für alle Anbieter.

[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) spezifiziert robots.txt-Crawlerregeln, keine Authentifizierung. Produktsteuerungen und nutzerinitiierte Zugriffe erfordern die Prüfung der jeweiligen Anbieterrichtlinie. XML-Sitemaps beschreiben mögliche URLs nach dem [Sitemap-Protokoll](https://www.sitemaps.org/protocol.html), keine Aufnahmegarantie.

## llms.txt: dokumentierter Vorschlag, keine bewiesene Intervention

Der [llms.txt-Vorschlag](https://llmstxt.org/) beschreibt eine Markdown-Übersicht mit Kontext und Links zu LLM-freundlichen Inhalten. Dies ist die Zweckbeschreibung des Vorschlagsautors, kein unabhängiger Nachweis besserer Retrieval- oder Zitationsergebnisse. Die Datei ersetzt weder robots.txt noch belegt sie, dass ein bestimmter Anbieter sie verarbeitet.

Tatsächliche Nutzung, unterstützter Umfang, Entdeckungsmechanismus und nachgelagerte Effekte benötigen anbieterspezifische Dokumentation oder ein explizites Experiment. Diese Notiz führt weder llms.txt noch Crawlerregeln oder Sitemap-Konfiguration ein.

## Festzuhaltende Fragen

- Welcher Client rief die Ressource tatsächlich ab, und lässt sich seine Identität über einen fälschbaren User-Agent hinaus verifizieren?
- Stammten Inhalte aus Index, frischem Abruf, Cache, API oder Connector?
- Welche Repräsentation mit welchem Zeitstempel erreichte das nachgelagerte System?
- Welche zweckspezifische Regel galt, und was bleibt unbekannt?
- Erfolgten Extraktion, Retrieval oder Zitierung statt lediglich eines HTTP-Besuchs?

Für spätere Beobachtungen zu [EXP-003](/de/05-experiments/exp-002/) Produkt/Funktion, Datum, URL, Antwort, Agentverifikation, Rendering-Bedingungen, Berechtigungen und genaues Ergebnis erfassen. Der vorgeschlagene Experimentstatus bleibt unverändert.

## Vertiefung

[Anbietervergleich](/de/03-notes/ai-search-provider-access/), [Literatur zu Rendering und Crawling](/de/02-literature/rendering-crawling/), [HTML-Verarbeitung](/de/02-literature/html-content-processing/) und [Beschaffungsglossar](/de/13-reference/glossary/#content-acquisition).
