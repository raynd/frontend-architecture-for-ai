---
title: Website- und Inhaltsarchitektur
description: Entscheidungen zu Inhalten, HTML, Auslieferung und Qualität mit Forschungsfragen und Leitlinienkandidaten verbinden.
---

Website-Architektur umfasst redaktionelle Informationen, Content-Modelle, Dokumentstruktur, Implementierung und Auslieferung – nicht nur semantisches HTML. Diese Entscheidungen beeinflussen, was eine Website einem Client anbietet; was ein externes System übernimmt oder nutzt, muss getrennt untersucht werden.

Eine Taxonomie möglicher Konsumenten und Beschaffungswege bietet die [Landschaft externer Informationssysteme](/de/knowledge/system-landscape/). Website-Markup hat potenziell direktere Bedeutung, wenn der benannte Weg Seiten-HTML verarbeitet, als bei einem normalisierten Feed, API-Datensatz oder bestehenden Index.

## Inhalte und Dokumentstruktur

Die [Literatur zu semantischem HTML und DOM](/de/02-literature/semantics-dom/) und der [Leitlinienbereich Content-Architektur](/de/07-guidelines/content-architecture/) formulieren Fragen zu Überschriften, Beziehungen, Abschnitten und Extraktion. Der [Leitlinienbereich zu semantischem HTML](/de/07-guidelines/semantics-dom/) enthält illustrative Musterkandidaten, keine validierten GEO-Empfehlungen. Das [Glossar](/de/13-reference/glossary/) enthält Terminologie und Elementdefinitionen.

DOM-Komplexität (Knotenzahl, Verschachtelung, Tiefe und Strukturmuster) von DOM-Rauschen trennen. DOM-Rauschen bezeichnet Inhalte oder Markup, die für eine definierte Extraktionsaufgabe als irrelevant eingestuft werden. Ein Verhältnis von Inhalt zu Rauschen ist nur für eine benannte Repräsentation, Aufgabe, Annotation, gemeinsame Einheit und Nenner aussagekräftig. Navigation, Haftungsausschlüsse, Rechtshinweise, wiederholte Komponenten und Metadaten können relevant sein; sie sind nicht standardmäßig Rauschen. Extraktions-Precision und -Recall messen anhand einer festgelegten Referenz unterschiedliche Eigenschaften und sind weder Synonyme für Komplexität noch für das Verhältnis Inhalt/Rauschen.

[Literatur zu strukturierten Daten](/de/02-literature/structured-data/) und [Entitätenarchitektur](/de/07-guidelines/entities/) behandeln Metadaten und Entitätsbeziehungen. Strukturierte Daten, sichtbare Inhalte und zusätzliche Fakten sind unterschiedliche Variablen; ihre Nutzung muss für den jeweiligen Konsumenten belegt werden.

Das explorative [Projekt zur Mehrfachrepräsentation](/de/03-notes/research-projects/multi-representation/) verbindet semantisches HTML, Content-Modellierung, Markdown, Headless CMS und strukturierte Daten mit einer AEM-Fallstudie; seine Kandidaten sind keine freigegebenen Leitlinien.

## Implementierung und Auslieferung

Der [Literaturbereich zu Rendering und Crawling](/de/02-literature/rendering-crawling/) und [EXP-003](/de/05-experiments/exp-002/) untersuchen die Verfügbarkeit bei unterschiedlichen Rendering-Strategien. Bezeichnungen wie SSR, SSG, CSR und Hybrid beschreiben für sich genommen weder die genaue initiale Antwort noch das gerenderte DOM oder das Crawler-Verhalten. Auch Routing, Caching, Hydration und Fehlerbehandlung prägen den Zugriff.

## Übergreifende Qualität und Evaluation

[Barrierefreiheit](/de/07-guidelines/accessibility/) und [Performance](/de/07-guidelines/performance/) haben eigenständige menschzentrierte und technische Begründungen. Konformität oder schnellere Auslieferung belegt für sich genommen keine Vorteile bei Retrieval oder Zitierung. Auch Inhaltsqualität, Herkunft, Sicherheit, Mehrsprachigkeit und Wartbarkeit müssen im jeweiligen Kontext bewertet werden.

Die Forschungsgrenzen stehen unter [Umfang](/de/01-foundation/scope/) und [Forschungsfragen](/de/01-foundation/questions/); zur stufenbezogenen Messung siehe [Beschaffung, Verarbeitung und Evaluation](/de/knowledge/processing-and-evaluation/).

Das Thema [GEO und KI-Sichtbarkeit](/de/knowledge/geo-and-ai-visibility/) trennt Anwendungsresultate und anbieterspezifische Audits von direkt gemessenen Frontend- oder Extraktionseffekten. Der berichtete Audit-Score in EXP-006 ist nicht verifiziert und kein Beleg dafür, dass DOM-Rauschen den Score verursacht hat.

## Forschungsbezüge und nächste Themen

- **Dokumentstruktur:** [PAPER-002](/de/03-notes/paper-notes/simpdom/) und [PAPER-003](/de/03-notes/paper-notes/dom-lm/) liefern indirekten Kontext für die aktiven [H-001](/de/04-hypotheses/h-001/) und [EXP-001](/de/05-experiments/exp-001/) sowie die geplante [H-003](/de/04-hypotheses/h-002/). Die [Evidenzmatrix](/de/06-evidence/matrix/) dokumentiert die Grenzen; der [Semantik-Leitlinienbereich](/de/07-guidelines/semantics-dom/) enthält einen nicht freigegebenen Kandidaten.
- **Auslieferung und Metadaten:** Die vorgeschlagenen [H-004](/de/04-hypotheses/h-003/) / [EXP-003](/de/05-experiments/exp-002/) betreffen Rendering; [H-005](/de/04-hypotheses/h-004/) / [EXP-004](/de/05-experiments/exp-003/) strukturierte Daten. Siehe die Leitlinienbereiche [Rendering](/de/07-guidelines/rendering/) und [strukturierte Daten](/de/07-guidelines/structured-data/), nicht freigegebene Empfehlungen.
- **Inhaltsorganisation:** Die vorgeschlagene [H-006](/de/04-hypotheses/h-005/) enthält die getrennt bewertete, in [H-007](/de/04-hypotheses/h-006/) bewahrte Retrieval-Aussage; [EXP-005](/de/05-experiments/exp-004/) und der [Leitlinienbereich Content-Architektur](/de/07-guidelines/content-architecture/) verknüpfen die Fragen. Die [Architekturbeobachtungen](/de/03-notes/architecture-observations/) sind Notizen, keine Erkenntnisse.

Künftige Fachseiten könnten Informationsarchitektur, Content-Modellierung, DOM-Architektur, Metadaten und Herkunft sowie Qualitätsmerkmale behandeln; erst bei ausreichend substanziellem Material ergänzen.
