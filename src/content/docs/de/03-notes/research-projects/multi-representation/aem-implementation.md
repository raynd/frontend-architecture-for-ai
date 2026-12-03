---
title: Implementierung mit AEM as a Cloud Service
description: Vorgeschlagene AEM-Architektur, Erzeugungsstrategien und Schutzmaßnahmen.
---

**Fallstudie, keine Adobe-Produktfunktion oder implementierte Lösung.** Dokumentation und Grenzen stehen in den [Quellen](/de/03-notes/research-projects/multi-representation/sources/). Ein nativer AEM-Generator für `llms.txt` wurde nicht verifiziert.

## Dokumentierte Bausteine

AEM nutzt JCR/Oak für Inhalte sowie Sling-Ressourcen und Rendering; Sites-Seiten bestehen aus Komponenten und Templates. Sling Models können Inhalt und Logik für HTML über HTL bereitstellen. Content Fragment Models beschreiben strukturierte, seitenunabhängige Inhalte; GraphQL oder die JSON Content Fragment Delivery OpenAPI liefern Fragmente auf Preview/Publish. Ein Fragment ist **nicht** automatisch eine vollständige Sites-Seite: Template-Inhalte, vererbte Komponenten, Personalisierung, Commerce-Daten und Laufzeitzustände können fehlen.

Laut Delivery-OpenAPI-Dokumentation kann die Aktivierung eine Adobe-Supportanfrage erfordern; CDN-Caching mit festen Headern, 429/`Retry-After` und fehlende repository-ACL-basierte Autorisierung sind zu beachten. Aktuelle Berechtigung und Sicherheitsanforderungen prüfen. Adobes Sling-Model-Exporter-Tutorial behandelt JSON-Export für AEM 6.4/6.5; Cloud-Anwendbarkeit und Konfiguration sind gesondert zu prüfen, Markdown-Export wäre individuell.

## Drei Ansätze

| Ansatz                              | Machbarkeit und Vollständigkeit                                                                                                                                                                             | Betrieb, Leistung und Divergenz                                                                                                                                |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Strukturiertes Modell → Markdown | Eigener Generator über publizierte Fragment-APIs oder explizit entwickelten Seiten-/Komponentenexport. Typisierte Felder können Entitäts-IDs bewahren; Komposition und Referenzen müssen zugeordnet werden. | Potenziell ohne HTML-Extraktion; Modell- und Serializerpflege, API-Limits, Snapshots und Abhängigkeiten beachten. Inhalte außerhalb des Modells können fehlen. |
| 2. Publiziertes HTML → Markdown     | Eigener Abruf, optionales Browser-Rendering und Konvertierung freigegebener öffentlicher Seiten; erfasst Komposition im gewählten Zustand.                                                                  | Extraktions- und JS-Kosten, Template-Rauschen, Parserverluste, Berechtigungen und Cache-Alter bergen Fehler. Ein Snapshot deckt nicht alle Zustände ab.        |
| 3. Hybrid                           | Eigene Modellprojektion mit ausgewählten Prüfungen oder Ergänzungen aus gerendertem HTML, verbunden über stabile Seiten-/Entitäts-IDs und Sprache.                                                          | Potenziell vollständiger, aber höchster Abgleichsaufwand; Feldzuständigkeit und Konflikte definieren statt inkompatible Zustände still zu verbinden.           |

Keiner ist ohne Messung grundsätzlich genauer oder kostengünstiger. Gleiche publizierte Fakten, Sprachen, kanonische URL und Revision vergleichen; Rechtstexte, Medienbeschreibungen, Tabellen und Beziehungen erfassen.

## Referenzarchitektur und Lebenszyklus

```text
Author: Modelle + Seiten-/Komponentenkomposition + Freigaben
        | Publikation/Depublikation (Inhalte und Abhängigkeiten)
Publish: HTML via Sling/HTL -----> Dispatcher -----> Adobe CDN -----> Browser/Crawler
         publizierte Fragmente/API --\
         publizierter HTML-Snapshot -+--> eigener Generator / Abgleich
                                     |    -> versionierte öffentliche Artefakte:
                                     |       Markdown, optional llms.txt, JSON-LD
                                     |    -> Validierung + Release + Cache-Strategie
                                     +--> Audit-Manifest + Monitoring
Cloud Manager: Deployment von Code/Konfiguration, nicht jeder Inhaltsfreigabe
```

Generator, Artefaktspeicher, Routing, Events und Invalidierung sind **individuell**. Öffentliche Auslieferung und Zugriffsschutz vor Implementierung festlegen; keine Author-only- oder personalisierten Inhalte offenlegen. HTML kann die kanonische Browser-URL sein; das Verhalten für Alternativdateien je Verbraucher prüfen.

1. Benötigte Inhalte und Modelle publizieren; tatsächliche Verfügbarkeit der veröffentlichten Revision prüfen. Seitenabhängigkeiten, Sprache und Freigabe auflösen; Revision und Quellzeitpunkte protokollieren.
2. Idempotente Verarbeitung nach Seite, Sprache und Revision einreihen. Adobe dokumentiert AEM Events/Adobe I/O ohne garantierte vollständige Zustellung; benötigte Event-Typen in der Umgebung prüfen. Regelmäßig mit publiziertem Inventar abgleichen; fehlende, doppelte und verspätete Events sowie Retries behandeln.
3. Staging erzeugen; Fakten, Entitäten, Links, Sprache und Publikationsstatus prüfen. Bei fehlenden Abhängigkeiten sichtbar fehlschlagen. Manifest und Artefakte erst nach Prüfung freigeben. Bei Depublikation, Ablauf oder Zugriffsänderung Derivate entfernen/einschränken und Referenzen invalidieren.
4. Dispatcher und CDN getrennt konfigurieren und testen: ein Seiten-Flush garantiert keine Aktualität aller Derivate oder CDN-Caches. TTL, veraltete Antworten und Versionierung je Ausgabe festlegen; Publikationslatenz und fehlgeschlagene Invalidierungen überwachen. Private Antworten nicht gemeinsam cachen.

## Auslöser

**Nach Publikation** ist für häufig geänderte öffentliche Inhalte ein bevorzugter Kandidat, mit Abgleich und definiertem Konsistenzfenster. **Zeitgesteuert** ist einfacher, aber durch Intervall und Fehlerbehandlung begrenzt. **Build-Zeit** passt zu mit Code deployter Dokumentation, nicht unabhängig publizierten Inhalten. **Zur Anfragezeit** entfällt ein gespeichertes Artefakt, aber Latenz, Last, Fehler, Cache und Berechtigung sind zu behandeln; gecachte APIs garantieren keine Frische. Kombinationen sind möglich.

Für AEM-Hintergrundverarbeitung empfiehlt Adobe fortsetzbare Sling Jobs und deren Scheduler; mindestens einmalige Ausführung erfordert Idempotenz. Adobe warnt vor Sling Commons Scheduler für garantierte Planung, persistent genutztem flüchtigem Dateisystem, lokaler Event-Beobachtung, Reverse Replication und eigenen Replication Agents. AEM-Code und Konfiguration via Cloud Manager deployen; externe Dienste separat verwalten.
