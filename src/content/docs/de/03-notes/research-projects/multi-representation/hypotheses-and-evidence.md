---
title: Hypothesen und Evidenz zur Mehrfachrepräsentation
description: Lokale ungeprüfte Hypothesen mit Unterstützung, Gegenargumenten, Unbekanntem und Falsifikationsbedingungen.
---

Dies sind **projektspezifische explorative Hypothesen**, keine kanonischen `H-###`-Einträge oder gesicherten Befunde. Evidenzbezeichnungen beschreiben Quellentypen, keine Projektbewertung A–D. „Keine direkte Gegenevidenz gefunden“ belegt nicht deren Fehlen. Siehe [Experimententwurf](/de/03-notes/research-projects/multi-representation/experiment-design/) und [Quellen](/de/03-notes/research-projects/multi-representation/sources/).

## MR-H1 — Modellbasiertes Markdown reduziert Extraktionsfehler

- **Unterstützung:** Ein strukturiertes Modell kann Felder und Referenzen explizit kodieren (Adobe-Dokumentation); dies ist eine Fähigkeit, kein gemessener Vorteil.
- **Gegenargument:** HTML-basierte Ausgaben können Komposition enthalten, die im Modell fehlt; [PAPER-001](/de/03-notes/paper-notes/htmlrag/) zeigt den möglichen Wert erhaltener HTML-Struktur, vergleicht aber nicht diese Erzeugungswege.
- **Unbekannt:** Vollständigkeit des Mappings und tatsächliche Fehlerraten.
- **Test / Falsifikation:** B und C mit gleichem Verbraucher gegen unabhängig annotierte Fakten vergleichen. Ein vorab definiertes Konfidenzintervall, das einen relevanten B-Vorteil ausschließt oder mehr B-Fehler zeigt, widerspricht dem eingegrenzten Vorteil; ein Nulleffekt allein beweist keine Äquivalenz.

## MR-H2 — Markdown verbessert Retrieval in manchen Pipelines, nicht allgemein

- **Unterstützung:** Markdown macht textuelle Überschriften und Links verfügbar (CommonMark); ein Retrieval-Vorteil bleibt Hypothese.
- **Gegenargument:** PAPER-001 berichtet kontextabhängige QA-Vergleiche mit HTML- und Markdown-Konvertierungen, keine universelle Überlegenheit.
- **Unbekannt:** Wechselwirkungen von Retriever, Tokenizer, Chunking, Korpus und Budget.
- **Test / Falsifikation:** abgestimmte Markdown- und HTML-Inputs mit fester Pipeline vergleichen; ein reproduzierbarer Vorteil in einem definierten Szenario unterstützt die Existenzbehauptung. Sein Fehlen in definierten repräsentativen Szenarien schwächt sie, widerlegt aber nicht jede mögliche Pipeline.

## MR-H3 — Strukturierte Modelle bewahren mehr Entitätsbeziehungen

- **Unterstützung:** Typisierte Fragmentmodelle und JSON-LD können Beziehungen explizit kodieren; Vollständigkeit und Korrektheit folgen daraus nicht.
- **Gegenargument:** Publiziertes HTML kann im Fragment fehlende Beziehungen enthalten; HTML-aware Modelle in [PAPER-002](/de/03-notes/paper-notes/simpdom/) und [PAPER-003](/de/03-notes/paper-notes/dom-lm/) nutzen strukturellen Kontext für bestimmte Aufgaben, nicht im CMS-Vergleich.
- **Unbekannt:** Referenz-Entitätsgraph und Abdeckung einzelner Felder.
- **Test / Falsifikation:** Entitäts-, Attribut- und Relationspräzision/-recall von B und C mit verblindeten IDs und Goldbeziehungen vergleichen. Ein definierter relevanter C-Vorteil oder Äquivalenzintervall ohne den erforderlichen B-Gewinn widerspricht der eingegrenzten Behauptung.

## MR-H4 — Semantisches HTML bleibt für HTML-Verbraucher wichtig

- **Unterstützung:** Google dokumentiert HTML-Akquise und Rendering; WHATWG und WCAG definieren Websemantik und Anforderungen an Barrierefreiheit.
- **Gegenargument:** Google verlangt für Search kein perfektes semantisches HTML; Verbraucher können Semantik ignorieren oder andere Inputs nutzen.
- **Unbekannt:** genutzte Signale und Extraktionsverbesserungen je Verbraucher.
- **Test / Falsifikation:** verifizierte Client-Anfragen erfassen und abgestimmte semantische/generische Seiten in HTML-Clients vergleichen. Die stärkere Aussage eines Vorteils für einen Extraktor ist widerlegt, wenn ein vorab definierter relevanter Gewinn ausgeschlossen wird. Die Existenz von HTML-Verbrauchern ist kein Experiment zu Retrieval-Effekten.

## MR-H5 — Synchronisierte Repräsentationen erweitern maschinellen Zugang

- **Unterstützung:** Verschiedene Schnittstellen können Clients mit unterschiedlichen Formaten bedienen; Cloudflare dokumentiert optionale Markdown-Antworten.
- **Gegenargument:** Zusätzliche URLs können duplizieren, divergieren, unbeabsichtigt Inhalte offenlegen oder ignoriert werden; Google Search nutzt `llms.txt` nicht als besonderes Signal.
- **Unbekannt:** tatsächliche Client-Auswahl und Betriebskosten.
- **Test / Falsifikation:** erfolgreichen Zugriff und tatsächliche Nutzung in einer definierten Client-Menge messen, einschließlich veralteter oder depublizierter Revisionen. Wächst die Abdeckung nicht um einen vorab definierten Wert oder scheitert die Konsistenzprüfung, ist die eingegrenzte Einsatzhypothese widerlegt.

## MR-H6 — Markdown kann modernes HTML nicht vollständig ersetzen

- **Unterstützung:** CommonMark sowie HTML/WCAG definieren unterschiedliche Ausdrucks- und Interaktionsfähigkeiten; Markdown kann rohes HTML oder Erweiterungen enthalten, deren Unterstützung variiert.
- **Gegenargument:** Markdown kann viele Textinhalte, Links und Bildbeschreibungen bewahren; Renderer können HTML erzeugen.
- **Unbekannt:** Erhalt der Fähigkeiten je Dialekt, Konvertierung und Verbraucher.
- **Test / Falsifikation:** definierten einfachen Markdown-Dialekt und HTML anhand einer Fixture-Matrix mit Formularen, zugänglichen Namen/Zuständen und komplexen Tabellen vergleichen. Reproduziert der gewählte Markdown-Stack alle festgelegten Semantiken und Interaktionen, gilt die Aussage für diesen Stack nicht; keine Verallgemeinerung auf alle Dialekte.

## MR-H7 — Modellqualität kann wichtiger sein als Ausgabeformat

- **Unterstützung:** Typisierte Inhalte, stabile Referenzen und vollständiges Publikationsmapping können mehrere Ausgaben konsistent halten; dies ist Architekturüberlegung, kein Messergebnis.
- **Gegenargument:** Ein reichhaltiges Modell kann schlecht serialisiert werden; ein guter HTML-Extraktor kann in einem schwachen Serializer fehlende Beziehungen erhalten.
- **Unbekannt:** Definition der Modellqualität, Übertragbarkeit und relative Effektgröße.
- **Test / Falsifikation:** einen separat ausreichend dimensionierten faktoriellen Vergleich ergänzen: hohe/niedrige Modellvollständigkeit × HTML/Markdown, mit kontrollierten Fakten und nachgelagerter Pipeline. Präregistrierte Effektgrößen und Interaktionen vergleichen; ein zuverlässig kleinerer Modelleffekt als ein festgelegter Formateffekt widerspricht der eingegrenzten Hypothese. A/B/C isoliert Modellqualität nicht.
