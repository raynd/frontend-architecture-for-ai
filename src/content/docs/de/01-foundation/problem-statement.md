---
title: Problemstellung
description: Forschungsproblem und Abgrenzung der Untersuchung.
---

Generative Such- und Antwortsysteme erstellen Antworten anhand von Inhalten aus Webquellen. Der Weg von der Frontend-Implementierung einer Seite bis zu den extrahierten, indexierten, abgerufenen und zitierten Inhalten ist jedoch nicht immer beobachtbar oder konsistent.

Web Scraping veranschaulicht ein verwandtes, umfassenderes Beschaffungs- und Verarbeitungsproblem: Ein erfolgreicher Seitenabruf belegt nicht, dass relevante Fakten, Beziehungen oder Einschränkungen extrahiert oder verstanden wurden. Scraper und KI-Agenten können unterschiedliche Zugangswege nutzen; eine gemeinsame Pipeline wird nicht vorausgesetzt.

Entscheidungen im Frontend – darunter Dokumentsemantik, DOM-Struktur, Rendering-Strategie, sichtbare Inhalte und strukturierte Metadaten – könnten Verarbeitungsschritte beeinflussen. Größe, Richtung und Allgemeingültigkeit dieser Effekte müssen belegt werden; sie dürfen nicht aus herkömmlichen SEO-Empfehlungen oder dem Verhalten eines einzelnen Systems abgeleitet werden.

Untersucht werden Zusammenhänge zwischen Frontend-Architektur und messbaren Ergebnissen wie Inhaltsverfügbarkeit, Extraktionstreue, Retrieval-Verhalten, Antwortqualität und Zitierverhalten. Ebenso werden Störfaktoren betrachtet, darunter Crawler-Richtlinien, Parser, Indexierung, Chunking, Modelländerungen und Query-Auswahl.

**Zu untersuchendes Problem:** Es fehlen reproduzierbare, quellenbezogene Belege, mit denen sich Frontend-Effekte von nachgelagertem Systemverhalten unterscheiden und angemessen qualifizierte Architektur-Empfehlungen begründen lassen.
