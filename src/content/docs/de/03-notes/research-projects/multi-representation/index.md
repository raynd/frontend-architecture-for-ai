---
title: Inhaltsarchitektur mit mehreren Repräsentationen
description: Explorative Forschung zu CMS- und HTML-basierten Repräsentationen für maschinelle Verbraucher.
---

**Status: explorative Forschung und Protokollentwurf, 2026-12-03. Es wurde kein Experiment durchgeführt und keine Richtlinie freigegeben.** `MR-H1`–`MR-H7` sind lokale Fragestellungen, keine kanonischen `H-###`-Einträge. Formale Hypothesen und Experimente benötigen eigene Markdoc-Einträge und eine Prüfung.

## Forschungsfragen

1. Bewahrt eine aus einem strukturierten Inhaltsmodell erzeugte Repräsentation Fakten und Beziehungen besser und unterstützt sie Retrieval besser als eine aus gerendertem HTML extrahierte, in einer definierten Pipeline?
2. Welche Rolle behalten semantisches HTML und der DOM, wenn manche Verbraucher Markdown oder andere Repräsentationen nutzen können?

Eine allgemeingültige Antwort ist offen. Anbieter und Produkte können unterschiedliche Inhalte entdecken, abrufen, rendern, normalisieren und durchsuchen. Verfügbarkeit von Markdown belegt weder dessen Nutzung noch die Repräsentation hinter einem Zitat.

## Umfang und Methode

Verglichen werden HTML, Markdown, kuratiertes `llms.txt`, strukturierte Daten, Sitemaps und APIs; AEM as a Cloud Service dient als Fallstudie. Barrierefreiheit, SEO, AEO, GEO und KI-Sichtbarkeit überschneiden sich, verfolgen aber unterschiedliche Ziele. Eine gezielte Prüfung datierter Primärquellen und der bestehenden [PAPER-001-Bewertung](/de/03-notes/paper-notes/htmlrag/) dient als Grundlage für kontrollierte Tests mit inhaltsgleichen Varianten und unabhängig annotierter Referenz. Dies ist keine systematische Literaturübersicht.

## Projektdokumente

- [Technischer Hintergrund](/de/03-notes/research-projects/multi-representation/technical-background/)
- [Inhaltszugriff der Anbieter](/de/03-notes/research-projects/multi-representation/ai-provider-content-access/)
- [AEM-as-a-Cloud-Service-Fallstudie](/de/03-notes/research-projects/multi-representation/aem-implementation/)
- [Experimententwurf](/de/03-notes/research-projects/multi-representation/experiment-design/)
- [Hypothesen und Evidenz](/de/03-notes/research-projects/multi-representation/hypotheses-and-evidence/)
- [Vorläufige Architekturempfehlungen](/de/03-notes/research-projects/multi-representation/architecture-recommendations/)
- [Kommentierte Quellen](/de/03-notes/research-projects/multi-representation/sources/)

## Verwandte Forschung

Die drei Wissenslandkarten behandeln [KI-Systeme](/de/knowledge/ai-systems/), [Website-Architektur](/de/knowledge/website-architecture/) sowie [Verarbeitung und Evaluation](/de/knowledge/processing-and-evaluation/). [H-001](/de/04-hypotheses/h-001/), die zurückgestellte [H-003](/de/04-hypotheses/h-002/) und [H-006](/de/04-hypotheses/h-005/) behandeln verwandte Fragen; die Retrieval-Aussage von [H-007](/de/04-hypotheses/h-006/) ist in H-006 zusammengeführt. Die vorgeschlagenen [EXP-001](/de/05-experiments/exp-001/) und [EXP-005](/de/05-experiments/exp-004/) verwenden unterschiedliche Vergleiche; [EXP-004](/de/05-experiments/exp-003/) betrifft JSON-LD.
