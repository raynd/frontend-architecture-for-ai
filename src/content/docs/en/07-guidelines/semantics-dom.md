---
title: Semantic HTML & DOM
description: Research area for semantic elements, hierarchy, and document structure.
---

## Topics

Semantic elements, heading hierarchy, document outline, landmark regions, main-content identification, DOM complexity, accessibility semantics.

## Candidate questions

- Which structural signals are preserved and used by tested extractors?
- Do document-level hierarchy and local label-value relationships affect extraction when content is held constant?
- Can extraction effects be isolated from text order, styling, nesting, and accessibility behavior?
- Do measured machine outcomes align with accessibility and HTML quality outcomes?

## Candidate principle to evaluate

Make the document hierarchy and local relationships between related content (for example, a label and its value) explicit in the DOM. Use semantic HTML where it accurately represents the content; do not add semantic elements or reduce nesting solely to target an extractor.

Web-scraping extraction is one context in which this candidate can be evaluated. Whether the structure helps a particular extractor preserve relevant content and relationships remains an empirical question.

DOM-LM and SimpDOM show that learned models can use DOM-tree or nearby-node context on selected extraction and question-answering benchmarks ([PAPER-003: DOM-LM](/en/03-notes/paper-notes/dom-lm/), [PAPER-002: SimpDOM](/en/03-notes/paper-notes/simpdom/)). Neither paper compares frontend implementations or semantic HTML with generic markup, nor evaluates GEO/AEO outcomes. This is a research-derived candidate, not an approved guideline. [H-002](/en/04-hypotheses/h-002-semantic-html/) and planned [EXP-002](/en/05-experiments/exp-002-entity-relationships/) examine product–attribute associations; [H-003](/en/04-hypotheses/h-002/) on section hierarchy is deferred. EXP-006 can assess an overall architecture transformation, but cannot attribute an observed effect to one structural choice. No project finding supports this candidate yet.

### Illustrative markup comparisons

These examples show patterns to evaluate, not experimentally proven GEO/AEO optimizations. “Less explicit” means the relationship relies mainly on visual styling or alignment; generic elements are not inherently wrong when they are appropriate.

**Less explicit hierarchy**

```html
<div class="article">
  <div class="page-title">DOM structure</div>
  <div class="section-title">Definition</div>
  <div class="body">The DOM represents a document as connected nodes.</div>
</div>
```

**Clearer hierarchy when this is a standalone article**

```html
<main>
  <article>
    <h1>DOM structure</h1>
    <section>
      <h2>Definition</h2>
      <p>The DOM represents a document as connected nodes.</p>
    </section>
  </article>
</main>
```

**Less explicit label-value relationship**

```html
<div class="specifications">
  <div class="labels">
    <span>Processor</span>
    <span>Memory</span>
  </div>
  <div class="values">
    <span>Apple M4 Pro</span>
    <span>24 GB</span>
  </div>
</div>
```

**Explicit label-value pairs when presenting term-description data**

```html
<dl>
  <div>
    <dt>Processor</dt>
    <dd>Apple M4 Pro</dd>
  </div>
  <div>
    <dt>Memory</dt>
    <dd>24 GB</dd>
  </div>
</dl>
```

The second pattern in each pair makes the intended relationship clearer in the markup. Whether either change measurably improves extraction must be tested with content held constant; these examples do not establish an effect on AI-search visibility, rankings, or citations.

No GEO/AEO recommendation is approved. Consider [EXP-001](/en/05-experiments/exp-001/) and relevant literature.
