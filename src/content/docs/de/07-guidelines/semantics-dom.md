---
title: Semantisches HTML und DOM
description: Forschungsbereich zu semantischen Elementen, Hierarchie und Dokumentstruktur.
---

## Themen

Semantische Elemente, Überschriftenhierarchie, Dokumentgliederung, Landmark-Regionen, Identifikation des Hauptinhalts, DOM-Komplexität und Barrierefreiheits-Semantik.

## Mögliche Forschungsfragen

- Welche strukturellen Signale bleiben erhalten und werden von getesteten Extractors verwendet?
- Beeinflussen dokumentweite Hierarchie und lokale Bezeichnung-Wert-Beziehungen die Extraktion, wenn der Inhalt konstant bleibt?
- Lassen sich Extraktionseffekte von Textreihenfolge, Styling, Verschachtelung und Barrierefreiheit isolieren?
- Stimmen gemessene maschinelle Ergebnisse mit Barrierefreiheit und HTML-Qualität überein?

## Zu prüfendes Prinzip

Die dokumentweite Hierarchie und lokale Beziehungen zwischen zusammengehörigen Inhalten (zum Beispiel Bezeichnung und Wert) im DOM explizit abbilden. Semantisches HTML verwenden, wenn es den Inhalt korrekt beschreibt; semantische Elemente nicht allein für einen Extractor ergänzen und Verschachtelungen nicht ohne Beleg reduzieren.

Die Extraktion beim Web Scraping ist ein Kontext, in dem dieser Kandidat geprüft werden kann. Ob die Struktur einem bestimmten Extractor hilft, relevante Inhalte und Beziehungen zu erhalten, bleibt eine empirische Frage.

DOM-LM und SimpDOM zeigen, dass gelernte Modelle DOM-Baum- oder Kontextinformationen benachbarter Knoten in bestimmten Extraktions- und Fragebeantwortungs-Benchmarks nutzen können ([PAPER-003: DOM-LM](/de/03-notes/paper-notes/dom-lm/), [PAPER-002: SimpDOM](/de/03-notes/paper-notes/simpdom/)). Keine der Studien vergleicht Frontend-Implementierungen oder semantisches mit generischem Markup; GEO-/AEO-Ergebnisse wurden ebenfalls nicht untersucht. Dies ist ein forschungsbasierter Kandidat, keine freigegebene Guideline. [H-002](/de/04-hypotheses/h-002-semantic-html/) und das geplante [EXP-002](/de/05-experiments/exp-002-entity-relationships/) untersuchen Produkt-Attribut-Zuordnungen; [H-003](/de/04-hypotheses/h-002/) zur Abschnittshierarchie ist zurückgestellt. EXP-006 kann eine Gesamttransformation der Architektur untersuchen, aber keinen beobachteten Effekt einer einzelnen Strukturentscheidung zuordnen. Bisher stützt keine Projekterkenntnis diesen Kandidaten.

### Veranschaulichende Markup-Vergleiche

Diese Beispiele zeigen zu untersuchende Muster, keine experimentell belegten GEO-/AEO-Optimierungen. „Weniger explizit“ bedeutet, dass die Beziehung hauptsächlich von visueller Gestaltung oder Ausrichtung abhängt; generische Elemente sind nicht grundsätzlich falsch, wenn sie passend eingesetzt werden.

**Weniger explizite Hierarchie**

```html
<div class="article">
  <div class="page-title">DOM-Struktur</div>
  <div class="section-title">Definition</div>
  <div class="body">Das DOM bildet ein Dokument als verbundene Knoten ab.</div>
</div>
```

**Klarere Hierarchie für einen eigenständigen Artikel**

```html
<main>
  <article>
    <h1>DOM-Struktur</h1>
    <section>
      <h2>Definition</h2>
      <p>Das DOM bildet ein Dokument als verbundene Knoten ab.</p>
    </section>
  </article>
</main>
```

**Weniger explizite Bezeichnung-Wert-Beziehung**

```html
<div class="specifications">
  <div class="labels">
    <span>Prozessor</span>
    <span>Arbeitsspeicher</span>
  </div>
  <div class="values">
    <span>Apple M4 Pro</span>
    <span>24 GB</span>
  </div>
</div>
```

**Explizite Bezeichnung-Wert-Paare für Begriff-Beschreibung-Daten**

```html
<dl>
  <div>
    <dt>Prozessor</dt>
    <dd>Apple M4 Pro</dd>
  </div>
  <div>
    <dt>Arbeitsspeicher</dt>
    <dd>24 GB</dd>
  </div>
</dl>
```

Die jeweils zweite Variante macht die beabsichtigte Beziehung im Markup klarer. Ob eine Änderung die Extraktion messbar verbessert, muss bei konstantem Inhalt getestet werden; diese Beispiele belegen keine Wirkung auf Sichtbarkeit, Rankings oder Zitationen in KI-Suchen.

Es ist keine GEO-/AEO-Empfehlung freigegeben. [EXP-001](/de/05-experiments/exp-001/) und relevante Literatur berücksichtigen.
