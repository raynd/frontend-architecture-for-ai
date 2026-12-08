# EXP-001: preparation tools

This is **not a completed experiment**. The researcher approved comparing all six corresponding local routes in `pairs.json`, expanding the originally documented five-pair scope. Content parity, human-reviewed ground truth, question set and model remain unresolved. Do not use these tools to infer extraction quality or an architecture effect.

The researcher approved the running modern endpoint at `http://localhost:3100` instead of the protocol's `http://localhost:3001`; the legacy endpoint is `http://localhost:3000`. This is a documented deviation, not a change to the website applications.

The research application contains the full proposed development phases, artifact contracts, validation gates and open decisions in the [English EXP-001 record](../../src/content/docs/en/05-experiments/exp-001.mdoc#harness-implementation-plan) and [German EXP-001 record](../../src/content/docs/de/05-experiments/exp-001.mdoc#implementierungsplan-für-den-versuchs-harness). The app records are the source of truth for the plan; this README documents what can currently be run.

**Deutsch:** Für EXP-001 sind sechs Seitenpaare in `pairs.json` freigegeben. Der Legacy-Host ist Port 3000, der moderne Host abweichend vom ursprünglichen Protokoll Port 3100. Das Strukturwerkzeug und synthetische Tests sind vorbereitet; Erfassung, Extraktion, Annotation und Auswertung fehlen noch. Der [Implementierungsplan](../../src/content/docs/de/05-experiments/exp-001.mdoc#implementierungsplan-für-den-versuchs-harness) beschreibt die weiteren Phasen und Freigaben. Inhaltsparität und Ground Truth sind noch nicht geprüft.

## Structural measurements

`dom_metrics.py` describes a saved input; it does not fetch, render, extract semantic facts or evaluate correctness. Its `--input-kind` records whether the file contains HTTP HTML, a serialized rendered DOM, or synthetic HTML. It accepts a file path and prints JSON to standard output, including its SHA-256 and input byte length. It does not write or overwrite captures.

Use the isolated experiment environment:

```sh
python3.12 -m venv research_resources/exp-001/.venv
research_resources/exp-001/.venv/bin/python -m pip install -r research_resources/exp-001/installed-requirements.txt
PLAYWRIGHT_BROWSERS_PATH="$PWD/research_resources/exp-001/browsers" research_resources/exp-001/.venv/bin/python -m playwright install chromium
research_resources/exp-001/.venv/bin/python -m unittest discover -s experiments/exp-001 -p 'test_*.py'
research_resources/exp-001/.venv/bin/python experiments/exp-001/dom_metrics.py --input-kind synthetic /path/to/synthetic.html
```

The installed dependency snapshot and browser version record are local, ignored files at `research_resources/exp-001/installed-requirements.txt` and `research_resources/exp-001/environment.json`. Keep these files when recreating the environment. The browser check used synthetic HTML only. Neither package installation nor the browser check evaluated study pages.

The parser is Beautiful Soup's `html.parser` for **both** input kinds; this is a parsed-tree description, not a direct browser DOM measurement. Parser repair and browser serialization may change the tree; do not treat the results as identical to browser node counts. The document node has depth zero; all children, including whitespace text, comments and doctypes, count as nodes. Doctypes and declarations are `other`. Text under script and style is counted as text nodes but excluded from text bytes.

Depth and branching summaries report count, mean and maximum. All-node branching counts direct children, including leaves in the `all_nodes` mean and excluding them from `non_leaf_nodes`. Element branching counts direct element children, including elements with none in the `elements` mean and excluding them from `non_leaf_elements`. Tag counts provide paragraph, list, table, link and image counts. Generic and semantic tag sets are explicitly listed in the code and describe categories, not quality. Attribute counts count elements having each attribute; role counts count role tokens. Heading jumps are descriptive, not automatic errors. Metadata includes title, canonicals, meta tags, and parsed or invalid JSON-LD.

The text-to-markup ratio divides UTF-8 bytes of included parsed text by UTF-8 bytes of the entire serialized parsed tree. It is not a token ratio. Input bytes describe the saved file, not necessarily compressed wire bytes. Empty denominators are `null`.

## Remaining stages

Acquisition, browser capture, discovery, extraction, semantic/ESG processing, human annotation, model evaluation and paired analysis are not implemented or executed here. Do not treat synthetic tests, package installation or server availability as experimental results. Preserve captures under ignored `research_resources/exp-001/`, rather than committing source content, and use unique run directories to avoid overwriting data when acquisition is implemented.
