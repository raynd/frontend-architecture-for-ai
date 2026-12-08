import unittest

from dom_metrics import describe_html


class DomMetricsTests(unittest.TestCase):
    def test_nodes_structure_and_excluded_script_text(self):
        html = b'<html><body><main role="main"><h1>Hi</h1><h3>Next</h3><!--note--><script>hidden</script></main></body></html>'
        result = describe_html(html, "synthetic")
        self.assertEqual(result["nodes"]["element"], 6)
        self.assertEqual(result["nodes"]["text"], 3)
        self.assertEqual(result["nodes"]["comment"], 1)
        self.assertEqual(result["nodes"]["total"], 11)
        self.assertEqual(result["depth"]["all_nodes"]["max"], 5)
        self.assertEqual(result["included_text_utf8_bytes"], 6)
        self.assertEqual(result["roles"], {"main": 1})
        self.assertEqual(result["heading_level_increases_over_one"][0]["to"]["level"], 3)

    def test_json_ld_and_missing_metadata(self):
        html = b'<script type="application/ld+json">{"a":1}</script><script type="application/ld+json">{bad}</script>'
        result = describe_html(html, "synthetic")
        self.assertEqual([entry["valid"] for entry in result["metadata"]["json_ld"]], [True, False])
        self.assertIsNone(result["metadata"]["title"])
        self.assertEqual(result["included_text_utf8_bytes"], 0)

    def test_empty_document_and_doctype(self):
        empty = describe_html(b"", "synthetic")
        self.assertEqual(empty["nodes"]["total"], 1)
        self.assertIsNone(empty["text_to_serialized_html_ratio"])
        self.assertIsNone(empty["branching"]["non_leaf_nodes"]["mean"])
        result = describe_html(b"<!DOCTYPE html><p>x</p>", "synthetic")
        self.assertEqual(result["nodes"]["other"], 1)
        self.assertEqual(result["nodes"]["text"], 1)


if __name__ == "__main__":
    unittest.main()
