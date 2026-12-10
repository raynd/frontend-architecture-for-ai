---
title: GEO und KI-Sichtbarkeit
description: GEO und KI-Sichtbarkeit als Anwendungsgebiete mit anbieterspezifischen, messbaren Ergebnissen einordnen.
---

Generative Engine Optimization (GEO) bezeichnet Aktivitäten, die darauf zielen, wie Informationen oder Entitäten in generativen Such- und Antworterlebnissen entdeckt, repräsentiert, abgerufen oder zitiert werden. Answer Engine Optimization (AEO) wird für angrenzende, antwortorientierte Auffindbarkeit verwendet. Keiner der Begriffe bezeichnet einen einheitlich standardisierten Eingriff, Messwert oder Systemaufbau. Bedeutung und Messung sind für jede Untersuchung anzugeben.

## Verhältnis zu angrenzenden Bereichen

- **SEO** betrifft Auffindbarkeit und Darstellung in der konventionellen Suche, wie sie eine bestimmte Suchmaschine und Aufgabe definieren. Grundlagen der Suche können auch für suchgestützte generative Funktionen relevant sein.
- **GEO** ist ein Anwendungsbegriff für Sichtbarkeit, Repräsentation, Retrieval, Empfehlung oder Zuordnung von Quellen in generativer Suche. Es ist kein allgemeiner technischer Standard.
- **AEO** wird uneinheitlich für antwortorientierte Optimierung verwendet; statt eines einzelnen AEO-Scores das Zielsystem und Ergebnis definieren.
- **Zugänglichkeit für KI-Crawler** betrifft den Zugriff eines spezifizierten automatisierten Clients unter geltenden technischen und Richtlinienkontrollen. Zugriff ist weder Indexierung noch Retrieval oder Zitierung.
- **Inhaltsqualität, Herkunft, Autorität und externe Bestätigung** können die für Systeme verfügbaren Informationen beeinflussen; Umsetzung und Gewichtung sind jedoch produkt- und aufgabenabhängig.
- **Strukturierte Daten** können explizite Informationen für dokumentierte Konsumenten bereitstellen. Valides Markup belegt allein keine Nutzung durch ein bestimmtes KI-System.

## GEO-Audits und Sichtbarkeitsmessungen

Ein GEO-Audit ist eine anbieter- und methodenspezifische Bewertung. Vor Interpretation eines Scores Audit-Anbieter und Version, Datum, untersuchte Seiten oder Domain, Prompts und geprüfte Systeme, Skala und Richtung, Kategorien und Gewichtung, Datenquellen sowie die Frage erfassen, ob Zugriff, Erwähnungen, Antworten, Zitate, technische Signale oder eine Kombination gemessen werden. Wiederholbarkeit setzt eine stabile Stichprobe und Methode voraus; ein Score misst nicht unmittelbar die Sichtbarkeit in jedem externen System.

Ein „Content-to-noise“-Indikator eines Audits darf nicht mit dem Extraktionsmaß des Projekts gleichgesetzt werden, sofern Definitionen, Einheiten, Nenner und untersuchte Repräsentation nicht übereinstimmen. Ein Audit-Score ist kein Beleg dafür, dass DOM-Rauschen ein Ergebnis verursacht hat oder eine HTML-Änderung generative Sichtbarkeit verändert.

Die Dokumentation von Google Search Central ist ein begrenztes Beispiel für eine Anbieteraussage: Für AI Overviews und AI Mode beschreibt sie Ergebnisse aus dem Suchindex, mögliche verwandte Suchen, Grounding und Links zu Seiten, die Antwortinformationen stützen. Die Kontrolldokumentation unterscheidet Search-KI-Kontrollen, Google-Extended sowie Snippet- und Indexierungskontrollen. Diese Beschreibung gilt für die dokumentierten Google-Produkte und das jeweilige Datum, nicht für jede Gemini-Anfrage oder andere Anbieter.

## Was sich durch eine Website belegen lässt

Architektur kann eine bereitgestellte Seitenantwort, Repräsentation oder eingebettete Daten verändern. Sie belegt für sich genommen nicht, dass ein externes System die URL entdeckt, auswählt, eine Passage erhält, sie für eine Query abruft, ein Produkt empfiehlt oder die Seite zitiert. Einige Systeme erhalten stattdessen Feeds, APIs, Konnektoren oder Datensätze aus Indizes und Aggregatoren. Den spezifizierten Beschaffungsweg soweit möglich nachvollziehen und unbekannte Stufen kennzeichnen.

Ergebnisse getrennt halten:

`Zugriff → Extraktion/Repräsentation → Indexierung oder Speicherung → Retrieval → Antwort/Empfehlung → Quellenzuordnung`

Dies ist eine Mess-Checkliste, keine zwingende Pipeline. Eine Studie kann nur eine Stufe beobachten. Ein Zitat kann vorhanden sein, ohne jede Antwortaussage zu belegen; die aussagenbezogene Belegkraft separat bewerten.

## Forschungsstatus und Grenzen

Hier ist keine universelle GEO-Hypothese registriert. Die bestehenden H-001–H-006 behandeln begrenzte Fragen zu Architektur, Extraktion, Rendering, strukturierten Daten und lokalem Retrieval; sie belegen weder allgemeine KI-Sichtbarkeit noch Ergebnisse für kommerzielle Anbieter. Der berichtete Swiss-Life-GEO-Audit-Score 13 in [EXP-006](/de/05-experiments/exp-005/) bleibt ungeprüfter Hintergrund, keine Baseline, kein Ergebnis und keine Evidenz zu DOM-Rauschen.

Eine künftige GEO-Studie benötigt ein benanntes Produkt und eine konkrete Funktion, Beschaffungsweg, Query- und Seitenstichprobe, Beobachtungsdaten, Audit- oder Bewertungsmethode, Wiederholungsplan und Ergebnisdefinition. Bei einer Frage, ob Architektur einen GEO-Score verändert, muss zuerst geklärt werden, was der Score misst. Bei einer Frage, ob bessere Extraktion externe Zitate verändert, muss das System direkt beobachtet und Beschaffung, Retrieval, Antwortqualität und Quellenzuordnung müssen getrennt werden. Bis Design und Evidenz vorliegen, ist kein GEO-spezifischer Eingriff und keine Sichtbarkeitsempfehlung freigegeben.

## Quellen und Geltungsbereich

Quellen geprüft am 2026-12-10:

- **Offizielle Anbieter-Dokumentation von Google Search Central:** [Attribution and factuality](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) beschreibt Quellenauswahl und Zuordnung für generative KI-Funktionen der Google-Suche. Anbieteraussage, kein unabhängiges Experiment.
- **Offizielle Anbieter-Dokumentation von Google Search Central:** [Generative-AI-Kontrollen](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) dokumentiert bestimmte Google-Kontrollen und weist darauf hin, dass nicht alle entdeckten oder gecrawlten Inhalte indexiert oder verwendet werden. Produktbezogen und veränderlich.
- **Offizielle Gemini-Plattformdokumentation:** [Grounding with Google Search](https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search) dokumentiert eine API-/Plattformfunktion; keine vollständige Beschreibung der Gemini-Endkundenprodukte.
- Das [Projektglossar](/de/13-reference/glossary/) enthält Arbeitsdefinitionen für GEO, AEO, Grounding und Quellenzuordnung. Definitionen sind Terminologie, kein Wirkungsnachweis.

## Forschungsbezüge

- [H-001](/de/04-hypotheses/h-001/) und [EXP-001](/de/05-experiments/exp-001/) behandeln zusammengesetztes lokales HTML, Extraktion und Verständnis; sie testen keine Sichtbarkeit bei kommerziellen Anbietern. [H-002](/de/04-hypotheses/h-002-semantic-html/) und [EXP-002](/de/05-experiments/exp-002-entity-relationships/) untersuchen Produkt-Attribut-Zuordnungen. H-003 bleibt zurückgestellt, H-007 ist weiterhin in H-006 zusammengeführt und H-004 bis H-006 behalten ihre jeweiligen Rendering-, Structured-Data- und lokalen Retrieval-Umfänge.
- Der berichtete Score 13 ist ausschließlich in [EXP-006](/de/05-experiments/exp-005/) als ungeprüfte Beobachtungsmotivation dokumentiert. In der [Evidenzmatrix](/de/06-evidence/matrix/) gibt es kein GEO-Ergebnis; aktuelle [Leitlinien](/de/07-guidelines/) bleiben vorläufig und empfehlen keinen GEO-Eingriff.
- Die [Forschungsmethodik](/de/01-foundation/methodology/) verlangt eingegrenzte Quellen, reproduzierbare Beobachtungen und stufenbezogene Schlussfolgerungen. Die [Systemlandschaft](/de/knowledge/system-landscape/) ordnet mögliche Beschaffungswege ein; eine neue Hypothese oder ein Experiment ist erst sinnvoll, wenn System, Weg und messbares Ergebnis feststehen.

Weiter zur [Landschaft externer Informationssysteme](/de/knowledge/system-landscape/), den [Forschungsfragen](/de/01-foundation/questions/) und der [Evidenzrichtlinie](/de/07-guidelines/).
