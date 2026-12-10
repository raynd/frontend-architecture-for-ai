# EXP-001: preparation tools

This is **not a completed experiment**. The researcher approved comparing all six corresponding local routes in `pairs.json`, expanding the originally documented five-pair scope. Content parity, human-reviewed ground truth, question set and model remain unresolved. Do not use these tools to infer extraction quality or an architecture effect.

The researcher approved the running modern endpoint at `http://localhost:3100` instead of the protocol's `http://localhost:3001`; the legacy endpoint is `http://localhost:3000`. This is a documented deviation, not a change to the website applications.

The research application contains the full proposed development phases, artifact contracts, validation gates and open decisions in the [English EXP-001 record](../../src/content/docs/en/05-experiments/exp-001.mdoc#harness-implementation-plan) and [German EXP-001 record](../../src/content/docs/de/05-experiments/exp-001.mdoc#implementierungsplan-für-den-versuchs-harness). The app records are the source of truth for the plan; this README documents current implementation and use.

**Deutsch:** Für EXP-001 sind sechs Seitenpaare in `pairs.json` freigegeben. Der Legacy-Host ist Port 3000, der moderne Host abweichend vom ursprünglichen Protokoll Port 3100. Laufkonfiguration und begrenzte HTTP-Erfassung sind implementiert und synthetisch getestet; es wurde keine lokale Erfassung ausgeführt. Extraktion, Annotation und Auswertung fehlen weiterhin. Der [Implementierungsplan](../../src/content/docs/de/05-experiments/exp-001.mdoc#implementierungsplan-für-den-versuchs-harness) beschreibt Grenzen und Freigaben. Inhaltsparität und Ground Truth sind noch nicht geprüft.

## Portable setup and tests

The supported harness runtime is Python 3.12 or newer. `requirements.txt` exactly pins HTTPX, Beautiful Soup and their resolved runtime dependency closure; the harness verifies installed versions against those pins before acquisition. Tests use Python's standard-library `unittest`; no browser, crawler, local-model or extraction packages are required for phases 1–2.

```sh
python3.12 -m venv research_resources/exp-001/.venv
research_resources/exp-001/.venv/bin/python -m pip install -r experiments/exp-001/requirements.txt
research_resources/exp-001/.venv/bin/python -m unittest discover -s experiments/exp-001 -p 'test_*.py'
```

The ignored `environment.json` and `installed-requirements.txt` are historical records of the original local preparation environment, not the setup specification. They may contain tools outside the implemented scope.

## Structural measurements

`dom_metrics.py` describes a saved input; it does not fetch, render, extract semantic facts or evaluate correctness. Its `--input-kind` records whether the file contains HTTP HTML, a serialized rendered DOM, or synthetic HTML. It accepts a file path and prints JSON to standard output, including its SHA-256 and input byte length. It does not write or overwrite captures.

```sh
research_resources/exp-001/.venv/bin/python experiments/exp-001/dom_metrics.py --input-kind synthetic /path/to/synthetic.html
```

The parser is Beautiful Soup's `html.parser` for **both** input kinds; this is a parsed-tree description, not a direct browser DOM measurement. Parser repair and browser serialization may change the tree; do not treat the results as identical to browser node counts. The document node has depth zero; all children, including whitespace text, comments and doctypes, count as nodes. Doctypes and declarations are `other`. Text under script and style is counted as text nodes but excluded from text bytes.

Depth and branching summaries report count, mean and maximum. All-node branching counts direct children, including leaves in the `all_nodes` mean and excluding them from `non_leaf_nodes`. Element branching counts direct element children, including elements with none in the `elements` mean and excluding them from `non_leaf_elements`. Tag counts provide paragraph, list, table, link and image counts. Generic and semantic tag sets are explicitly listed in the code and describe categories, not quality. Attribute counts count elements having each attribute; role counts count role tokens. Heading jumps are descriptive, not automatic errors. Metadata includes title, canonicals, meta tags, and parsed or invalid JSON-LD.

The text-to-markup ratio divides UTF-8 bytes of included parsed text by UTF-8 bytes of the entire serialized parsed tree. It is not a token ratio. Input bytes describe the saved file, not necessarily compressed wire bytes. Empty denominators are `null`.

## Bounded HTTP acquisition

`pairs.json` is the only source of pair IDs and routes. The runner validates all six definitions and permits only `http://localhost:3000` for `legacy` and `http://localhost:3100` for `modern`. It requests only those routes, uses GET with a timeout, bounded retries and a 20 MiB response-body limit, disables environment proxies, and handles redirects manually. A redirect must remain on the same approved variant origin and resolve to the exact route of the requested pair; another pair's route is rejected even though it appears in `pairs.json`. Each pair currently defines one route, so there are no configured aliases: redirects to that same URL are rejected as loops. Other schemes, ports, hosts, paths, query strings and fragments are rejected before another request is made. It does not discover links or fetch external URLs.

Each target has a capture record under `metadata/captures/<pair-id>/<variant>.json`. Version-1 JSON records identify their schema with `schema_version: 1`. Every received HTTP response body—including redirect and failed-status responses—is preserved as raw bytes under `raw/http/<pair-id>/<variant>/`; oversized responses are capped, marked incomplete and explicitly failed. Capture metadata records pair/variant, requested/final URLs, UTC timestamps, status, response duration, a limited set of non-sensitive response headers, retry and redirect history, body length, SHA-256, artifact path and post-write integrity verification. `Set-Cookie` and authorization headers are not recorded. Network failures, HTTP errors and unexpected content types are explicit failures; the runner continues with remaining targets and writes partial results and a failed run manifest. A valid empty HTML response is retained and marked empty. Unique run directories are created without overwriting existing ones.

The version-1 run manifest at `manifests/run.json` records experiment/run IDs, run status, UTC timestamps, origins and limits, hashes of `pairs.json` and `requirements.txt`, all approved and selected pair definitions, Python and dependency versions, each target's status and stage status. Acquisition is the only implemented stage; content parity, extraction, annotation, comprehension and retrieval are marked `not_implemented`. Structured events are also appended to `logs/acquisition.jsonl`. Output is confined to the ignored `research_resources/exp-001/` tree.

The CLI validates its configuration before contacting a server and requires the explicit `--confirm-acquisition` flag. The following is an example command for a **future researcher-approved run**, not a command executed during implementation:

```sh
research_resources/exp-001/.venv/bin/python experiments/exp-001/acquire.py \
  --legacy-origin http://localhost:3000 \
  --modern-origin http://localhost:3100 \
  --confirm-acquisition
```

No acquisition has been run. Unit tests use only synthetic configurations, temporary directories and mocked HTTP responses; they do not contact local servers or external websites. The test command above validates software behavior, not website availability, content parity, extraction quality or an experiment result. Do not run the CLI without explicit researcher approval.

### Crawlee and discovery tools

Crawlee for Python was assessed against the fixed scope. Its current documentation describes `BeautifulSoupCrawler` and `ParselCrawler` as HTTP crawlers, `PlaywrightCrawler` as browser-based, and a shared `RequestQueue` that can accept dynamically enqueued requests. For twelve known local targets, an allowlisted HTTPX client gives more direct control of raw response bytes, retries, redirects and scope without adding a crawler or queue abstraction. Crawlee is therefore deferred, not installed. Robots, sitemap and link discovery are also deferred: these approved URLs are acquired directly, and discovery would expand the approved request set. See the [Crawlee quick start](https://crawlee.dev/python/docs/quick-start) and [first crawler documentation](https://crawlee.dev/python/docs/introduction/first-crawler) (accessed 10 December 2026).

## Remaining stages

Browser-rendered DOM capture, content parity and ground truth, extraction adapters, semantic/ESG processing, human annotation, model evaluation, retrieval and paired analysis are not implemented or executed. Do not treat synthetic tests, package installation or the historical report of server availability as experimental results. Preserve captures under ignored `research_resources/exp-001/`, rather than committing source content.
