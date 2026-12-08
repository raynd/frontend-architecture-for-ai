---
title: Architekturempfehlungen zur Mehrfachrepräsentation
description: Standardbasierte Erwägungen und nicht freigegebene Architekturvorschläge.
---

Dies sind **Forschungsnotizen, keine freigegebenen `FE-###`-Richtlinien**. Vor allgemeinen Empfehlungen gilt die [Evidenzrichtlinie](/de/07-guidelines/). Evidenz und Grenzen: [Quellen](/de/03-notes/research-projects/multi-representation/sources/) und [Hypothesen](/de/03-notes/research-projects/multi-representation/hypotheses-and-evidence/).

## Etablierte Standards und Anforderungen

HTML-Elemente entsprechend ihrer definierten Bedeutung verwenden und anwendbare WCAG-Erfolgskriterien für die tatsächliche Oberfläche prüfen. Überschriften, Tabellenköpfe, Links, Bedienelemente und Bildalternativen korrekt auszeichnen; eine separate Markdown-Datei ersetzt weder native Semantik noch Interaktion. Automatisierte Prüfungen sowie Tastatur- und Assistive-Technologie-Tests durchführen. Dies begründet sich durch Barrierefreiheit und Websemantik, **nicht** durch nachgewiesene KI-Ranking- oder Zitationseffekte.

## Evidenzgestützte, eng begrenzte Beobachtungen

Google dokumentiert HTML-Rendering in Search und dass `llms.txt` weder erforderlich noch spezielles Search-Signal ist. Adobe dokumentiert strukturierte Fragmentauslieferung und getrennte Cache-Ebenen. PAPER-001 berichtet kontextabhängige Ergebnisse ausgewählter RAG-Repräsentationen. Dies rechtfertigt Tests von Interoperabilität und Aktualität im jeweiligen Kontext, belegt aber keine Verbesserung von Drittanbieter-Retrieval durch CMS-Markdown. Keine evidenzgestützte `FE-###`-Richtlinie wurde freigegeben.

## Experimentelle Kandidaten

**Architekturkandidat:** Eine verwaltete Inhaltsquelle kann zusammen mit expliziter Seitenkomposition und Publikationsstatus semantisches HTML, optional Markdown, JSON-LD und APIs beliefern; Sitemaps und optional kuratiertes `llms.txt` dienen unterschiedlichen Entdeckungszwecken. Einige Ausgaben können stattdessen aus HTML abgeleitet werden, wenn dies die publizierte Seite besser erfasst. Ein einzelnes CMS ist nicht zwingend Quelle aller dynamischen oder externen Fakten.

- Markdown nur für einen benannten, verifizierten Verbraucher einsetzen und Auswahl und Nutzen messen. Quellrevision, Sprache, Zuordnung zur kanonischen Seite und Aktualität verwalten; Links prüfen, keine Entwürfe oder privaten Inhalte publizieren.
- Korrektes, barrierefreies HTML unabhängig von Alternativen erhalten. Quell-HTML, gerenderten DOM und tatsächliche Interaktion getrennt testen. HTML-zu-Markdown kann nicht wiederherstellen, was im gewählten Snapshot fehlt.
- JSON-LD als explizite strukturierte Repräsentation betrachten, nicht als Ersatz für korrekte sichtbare Inhalte; Schema und Entitätsreferenzen gegen freigegebene Daten prüfen.
- Für AEM modellbasiert prototypisieren, wenn publizierte Modelle und Seitenkomposition vollständig sind; sonst hybride Prüfungen oder HTML-Extraktion erwägen. Events, Abgleich, Invalidierung und TTL nach der [Fallstudie](/de/03-notes/research-projects/multi-representation/aem-implementation/) testen.

**Grenzen:** Private, personalisierte, schnell veränderliche, interaktive oder rechtlich eingeschränkte Inhalte können für öffentliche Markdown-Artefakte ungeeignet sein. Bei einfachen Websites kann der Pflegeaufwand unverhältnismäßig sein. Weder gutes HTML noch Markdown allein garantiert „KI-Bereitschaft“; Verbraucher und Ergebnisse definieren. Vor Aussagen über Extraktion, Retrieval oder Zitation die Varianten im [Protokollentwurf](/de/03-notes/research-projects/multi-representation/experiment-design/) vergleichen.
