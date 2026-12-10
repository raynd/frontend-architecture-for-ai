---
title: Landschaft externer Informationssysteme
description: Taxonomie der Systeme, die Website-Informationen entdecken, erhalten, verarbeiten, vergleichen oder nutzen können.
---

Diese Taxonomie ist eine Forschungslandkarte, keine universelle Pipeline. Ein Produkt kann mehrere Kategorien umfassen; sein Informationsweg kann je Funktion, Konto, Query und Datum variieren. Produktaussagen anhand datierter Dokumentation prüfen; unbekannte Beschaffungswege bleiben unbekannt.

## Systemkategorien

### A. Suchmaschinen und Webindizes

Konventionelle Websuche umfasst typischerweise die Entdeckung von Ressourcen, Crawling/Abruf, Verarbeitung, Aufnahme in einen Index, Ranking und Ergebnisdarstellung. Rendering, Snippets und Aufnahme hängen von der dokumentierten Suchmaschine und der jeweiligen Seite ab. Eine generative Funktion, die in die Suche integriert ist, kann Suchergebnisse oder verwandte Queries verwenden, legt dadurch aber nicht alle Verarbeitungsschritte offen.

Google Search Central beschreibt AI Overviews und AI Mode beispielsweise anhand von Ergebnissen aus dem Google-Suchindex, möglichen verwandten Suchen (Query Fan-out), Grounding und Quellenlinks. Dies ist eine Google-Aussage zu Search-Funktionen, kein Modell für alle Gemini-Erlebnisse oder andere Anbieter. Siehe die datierte [Notiz zum Anbieterzugriff](/de/03-notes/ai-search-provider-access/).

### B. KI-Such- und Antwortsysteme

Ein KI-Antworterlebnis kann ein Sprachmodell mit einem bestehenden Suchindex, einer Suche zur Anfragezeit, bereitgestellten Dokumenten, einem Direkt-URL-Werkzeug oder autorisierten Konnektoren kombinieren. Query-Umschreibung oder -Erweiterung, Kandidatenauswahl, Ranking, Grounding und Zitierung sind produktspezifisch. Ein Zitat ist keine vollständige Spur des Informationswegs.

Beispiele sind generative Google-Suchfunktionen, das dokumentierte optionale Google-Search-Grounding der Gemini API, ChatGPT Search und Perplexity. Dokumentation zu einer bestimmten API oder Funktion darf nicht auf jedes Produkt oder jede Anfrage übertragen werden.

### C. Einkaufsassistenten und generative Kundenreisen

Diese Systeme können Produktentdeckung, dialogischen Vergleich, Empfehlung, Katalognormalisierung, Händler-Feeds, Integrationen und Transaktionsschritte unterstützen. Ihre Oberflächen können strukturierte Katalogdaten statt des DOM öffentlicher Produktseiten verwenden.

**Shopping Muse** dient hier als konkretes Beispiel dieser Kategorie: Die Dynamic-Yield-Entwicklerdokumentation beschreibt eine Shopping-Muse-API und erklärt, dass Attribute empfohlener Produkte in Antworten aus einem Produkt-Feed stammen. Daraus geht nicht hervor, wie Händler den Feed befüllen, ob öffentliche Produktseiten gecrawlt werden oder wie jede Bereitstellung funktioniert. „Muse“ allein ist mehrdeutig; gemeint ist hier ausdrücklich [Dynamic Yield Shopping Muse](https://dy.dev/docs/muse), geprüft am 2026-12-10.

Google dokumentiert Merchant-Center-Produkt-Feeds und in Seiten eingebettete Produkt-Markups als unterschiedliche Wege zur Bereitstellung von Produktinformationen, mit verschiedenen Rollen für seine Oberflächen. OpenAI dokumentiert im Agentic-Commerce-Bereich Katalog-Feeds zur Produktentdeckung und zum Checkout in ChatGPT. Dies sind dokumentierte Produkteingaben, kein Beleg dafür, dass alle Einkaufsassistenten Feeds nutzen oder HTML ignorieren.

### D. Vergleichs- und Aggregationsportale

Versicherungs-, Finanzprodukt-, Reise-/Unterkunfts-, Energie-, Telekommunikations- und allgemeine Produktvergleichsdienste aggregieren Informationen für Vergleiche oder Entdeckung. Mögliche Beschaffungswege sind Partner- oder Händler-Feeds, APIs, Affiliate-Netzwerke, eingebettete strukturierte Daten, direktes Crawling/Scraping, Drittanbieter-Aggregatoren und manuelle oder redaktionelle Recherche.

Dies sind mögliche Wege, keine Behauptungen über ein bestimmtes Portal. Nicht voraussetzen, dass ein Portal die öffentliche Website jedes gelisteten Anbieters scrapt. Vor Schlussfolgerungen Datenquelle und Aktualisierungsprozess des konkreten Dienstes und Marktes feststellen.

### E. Unternehmens- und vertikale Informationssysteme

Unternehmenssuche, interne Wissensdatenbanken, Fach-Datenbanken, Branchenplattformen und vertikale Discovery-Tools können private Dokumente oder Datensätze über Konnektoren, APIs, Importe oder Datenanbieter indexieren. Berechtigungsbasierter Abruf kann ohne öffentliche Websuche arbeiten. Öffentliches Website-HTML kann für eine konkrete Antwort irrelevant sein, wenn das System einen separaten maßgeblichen Datensatz erhält.

### F. Automatisierte Beschaffungs- und Extraktionswerkzeuge

Werkzeuge decken verschiedene Funktionen ab: Crawler entdecken und planen URLs; HTTP-Clients rufen Antworten ab; Browser-Automatisierung kann einen gerenderten Zustand erfassen; Parser erstellen einen Baum; Hauptinhaltsextraktoren wählen Passagen aus; Informationsextraktoren identifizieren Entitäten, Werte und Beziehungen; Normalisierung bildet Ausgaben auf ein Zielschema ab. Ein Produkt kann Funktionen kombinieren, die Begriffe sind aber nicht austauschbar. Zugängliche Eingaben, Ausgaben, Konfigurationen und verborgene Schritte dokumentieren.

## Alternative Beschaffungswege

Ein externes System kann Website-bezogene Informationen auf einem oder mehreren dieser Wege erhalten:

1. Entdeckung im öffentlichen Web, Crawling und Indexierung.
2. Direkter Abruf einer bekannten URL.
3. Beschaffung einer browsergerenderten Seite.
4. Händler-, Produkt- oder Publisher-Feeds.
5. APIs, Partnerintegrationen oder Affiliate-Netzwerke.
6. In HTML eingebettete strukturierte Daten.
7. Drittanbieter-Aggregatoren oder ein vorhandener Suchindex.
8. Interne Konnektoren und Dokumentenspeicher.

Der Einfluss des Website-DOMs unterscheidet sich je Weg. Ein Extraktor auf Basis von Seiten-HTML kann auf ausgelieferte oder gerenderte Struktur reagieren. Ein System mit normalisiertem Feed hängt möglicherweise stärker von Feed-Schema und Datensatzqualität ab. Eine suchgestützte Antwort kann von Index- und Retrieval-Stufen abhängen, bevor ein generatives Modell Seiteninformationen erhält. Ein Portal über Partner-API kann stärker von dieser Integration als vom öffentlichen Seiten-Markup abhängen. Dies sind bedingte, zu prüfende Mechanismen, keine Aussagen über ein nicht benanntes System.

## Konzeptionelles Verarbeitungsmodell

Dieses Modell dient als Prüfliste möglicher oder vermuteter Stufen, nicht als vorgeschriebene Reihenfolge:

`Entdeckung → Beschaffung → Rendering → Parsing → Inhaltsextraktion → Informations-/Entitätsextraktion → Normalisierung → Indexierung oder Speicherung → Segmentierung/Chunking → Retrieval → Antwort, Empfehlung, Vergleich oder Zitierung`

Stufen können entfallen, anders angeordnet, kombiniert, wiederholt oder verborgen sein. Ein API-Feed kann Rendering und HTML-Parsing umgehen. Direkter URL-Zugriff benötigt keine Discovery. Eine Query kann aus einem bestehenden Index abrufen, statt einen neuen Crawl auszulösen. Website-Antwort und interne Verarbeitung eines externen Systems sind unterschiedliche Evidenzobjekte; nur Beobachtbares messen und System, Funktion sowie Datum benennen.

## Quellenhinweise

| Quelle (Status; geprüft am 2026-12-10)                                                                                                                                                         | Belegte Aussage, die hier verwendet wird                                                                                          | Grenze                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [Google: Attribution and factuality in Search generative AI features](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) (offizielle Anbieterdokumentation) | Google beschreibt für seine Search-KI-Funktionen Suchindex-Ergebnisse, verwandte Suchen, Grounding und verlinkte Quellen          | Anbieteraussage; kein universeller Ablauf und kein unabhängiger Test                    |
| [Google: Gemini API Search grounding](https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search) (offizielle Plattformdokumentation)                   | Die Gemini-Plattform dokumentiert ein optionales Google-Search-Grounding-Werkzeug und Grounding-Metadaten                         | API-/Plattformdokumentation; nicht jede Gemini-Antwort                                  |
| [Google: Share product data](https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google) (offizielle Search-Central-Dokumentation)                      | Google dokumentiert sowohl Produkt-Markup als auch Merchant-Center-Feeds und beschreibt deren unterschiedliche Verwendung         | Google-Oberflächen; beschreibt keine anderen Einkaufsplattformen                        |
| [Google Merchant Center: Structured data markup](https://support.google.com/merchants/answer/6069143) (offizielle Produktdokumentation)                                                        | Produkt-Markup kann unter angegebenen Bedingungen Website-Crawl-Feeds und Artikelaktualisierungen in Merchant Center unterstützen | Google-Produktdokumentation; keine Garantie für Entdeckung oder Aufnahme                |
| [OpenAI: Product feeds](https://developers.openai.com/commerce/specs) (offizielle Produktdokumentation)                                                                                        | OpenAI dokumentiert strukturierte Katalog-Feeds für Produktentdeckung und Checkout in ChatGPT                                     | Gilt für dokumentierte Funktion; Änderungen möglich, kein Beleg für andere ChatGPT-Wege |
| [Dynamic Yield: Shopping Muse](https://dy.dev/docs/muse) (offizielle Entwicklerdokumentation)                                                                                                  | Entwicklerdokumentation beschreibt eine Shopping-Muse-API und Produktdaten aus einem Produkt-Feed                                 | Belegt weder vorgelagerte Feed-Beschaffung noch öffentliches Crawling                   |

## Forschungsbezüge

- **Literatur und Bewertungen:** [HTML-Inhaltsverarbeitung](/de/02-literature/html-content-processing/), [PAPER-001 — HtmlRAG](/de/03-notes/paper-notes/htmlrag/) und [Notizen zum Anbieterzugriff](/de/03-notes/ai-search-provider-access/).
- **Hypothesen und Experimente:** [H-001](/de/04-hypotheses/h-001/) und [EXP-001](/de/05-experiments/exp-001/) behandeln begrenzte lokale HTML-Verarbeitung; sie belegen kein Verhalten externer Anbieter. [H-002](/de/04-hypotheses/h-002-semantic-html/) und [EXP-002](/de/05-experiments/exp-002-entity-relationships/) betreffen getrennt semantische Produkt-Attribut-Beziehungen.
- **Evidenz und Leitlinien:** Siehe [Evidenzmatrix](/de/06-evidence/matrix/) sowie die Leitlinienbereiche [Extrahierbarkeit](/de/07-guidelines/extractability/) und [Content-Architektur](/de/07-guidelines/content-architecture/). Keine Projekterkenntnis belegt einen universellen Beschaffungsweg oder eine allgemeine Systempipeline.

Verwandt: [KI-Suche und Informationssysteme](/de/knowledge/ai-systems/), [Beschaffung, Verarbeitung und Evaluation](/de/knowledge/processing-and-evaluation/) sowie [GEO und KI-Sichtbarkeit](/de/knowledge/geo-and-ai-visibility/).
