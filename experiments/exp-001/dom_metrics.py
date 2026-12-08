#!/usr/bin/env python3
"""Describe one saved HTML input; this does not evaluate extraction quality."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup, Comment, Declaration, Doctype, NavigableString, ProcessingInstruction, Tag


GENERIC_TAGS = frozenset({"div", "span"})
SEMANTIC_TAGS = frozenset(
    {
        "article", "aside", "blockquote", "caption", "dd", "details", "dl", "dt",
        "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6",
        "header", "main", "nav", "ol", "p", "section", "summary", "table", "tbody",
        "td", "tfoot", "th", "thead", "tr", "ul",
    }
)
RELEVANT_ATTRIBUTES = frozenset({"id", "lang", "alt", "href", "title", "role"})
NON_TEXT_STRINGS = (Comment, Declaration, Doctype, ProcessingInstruction)


def describe_html(data: bytes, input_kind: str) -> dict:
    soup = BeautifulSoup(data if data else "", "html.parser")
    tags = Counter()
    attributes = Counter()
    roles = Counter()
    node_counts = Counter()
    all_depths = []
    element_depths = []
    all_children = []
    element_children = []
    headings = []
    json_ld = []
    included_text_bytes = 0
    stack = [(soup, 0, False)]

    while stack:
        node, depth, excluded_text = stack.pop()
        all_depths.append(depth)
        children = list(node.children) if isinstance(node, (BeautifulSoup, Tag)) else []
        all_children.append(len(children))
        if isinstance(node, BeautifulSoup):
            node_counts["document"] += 1
        elif isinstance(node, Tag):
            node_counts["element"] += 1
            element_depths.append(depth)
            element_children.append(sum(isinstance(child, Tag) for child in children))
            tags[node.name] += 1
            excluded_text = excluded_text or node.name in {"script", "style"}
            for name in node.attrs:
                if name in RELEVANT_ATTRIBUTES or name.startswith("aria-"):
                    attributes[name] += 1
            for role in " ".join(node.get_attribute_list("role")).split():
                roles[role] += 1
            if node.name in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                headings.append({"level": int(node.name[1]), "text": node.get_text(" ", strip=True)})
            if node.name == "script" and node.get("type", "").lower() == "application/ld+json":
                try:
                    json_ld.append({"valid": True, "value": json.loads(node.string or node.get_text())})
                except json.JSONDecodeError as error:
                    json_ld.append({"valid": False, "error": str(error)})
        elif isinstance(node, NON_TEXT_STRINGS):
            node_counts["comment" if isinstance(node, Comment) else "other"] += 1
        elif isinstance(node, NavigableString):
            node_counts["text"] += 1
            if not excluded_text:
                included_text_bytes += len(str(node).encode("utf-8"))
        else:
            node_counts["other"] += 1
        stack.extend((child, depth + 1, excluded_text) for child in reversed(children))

    serialized_bytes = len(str(soup).encode("utf-8"))

    def summary(values):
        return {
            "count": len(values),
            "mean": sum(values) / len(values) if values else None,
            "max": max(values) if values else None,
        }

    metadata = [
        {"name": tag.get("name"), "property": tag.get("property"), "content": tag.get("content")}
        for tag in soup.find_all("meta")
    ]
    return {
        "input": {
            "kind": input_kind,
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
            "detected_encoding": soup.original_encoding,
            "parser": "beautifulsoup4 html.parser",
        },
        "nodes": {
            "total": len(all_depths),
            **{name: node_counts[name] for name in ("document", "element", "text", "comment", "other")},
        },
        "depth": {"all_nodes": summary(all_depths), "elements": summary(element_depths)},
        "branching": {
            "all_nodes": summary(all_children),
            "non_leaf_nodes": summary([count for count in all_children if count]),
            "elements": summary(element_children),
            "non_leaf_elements": summary([count for count in element_children if count]),
        },
        "tags": dict(sorted(tags.items())),
        "generic_elements": {"tags": sorted(GENERIC_TAGS), "count": sum(tags[tag] for tag in GENERIC_TAGS)},
        "semantic_elements": {"tags": sorted(SEMANTIC_TAGS), "count": sum(tags[tag] for tag in SEMANTIC_TAGS)},
        "headings": headings,
        "heading_level_increases_over_one": [
            {"from": previous, "to": current}
            for previous, current in zip(headings, headings[1:])
            if current["level"] > previous["level"] + 1
        ],
        "attributes": dict(sorted(attributes.items())),
        "roles": dict(sorted(roles.items())),
        "metadata": {
            "title": soup.title.get_text(strip=True) if soup.title else None,
            "canonical": [
                tag.get("href") for tag in soup.find_all("link", rel=lambda rel: rel and "canonical" in rel)
            ],
            "meta": metadata,
            "json_ld": json_ld,
        },
        "serialized_utf8_bytes": serialized_bytes,
        "included_text_utf8_bytes": included_text_bytes,
        "text_to_serialized_html_ratio": (
            included_text_bytes / serialized_bytes if serialized_bytes else None
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--input-kind", required=True, choices=("http-html", "rendered-dom", "synthetic"))
    args = parser.parse_args()
    print(json.dumps(describe_html(args.html.read_bytes(), args.input_kind), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
