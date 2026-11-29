import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from sync_sources import compare_links, parse_index  # noqa: E402


class SourceSyncTests(unittest.TestCase):
    def test_parse_index_extracts_title_url_and_description(self):
        content = """# API Reference
- [Get Started](https://developers.doku.com/get-started.md): API overview
- [Notification](https://developers.doku.com/notification.md)
"""
        self.assertEqual(
            parse_index(content),
            [
                {
                    "title": "Get Started",
                    "url": "https://developers.doku.com/get-started.md",
                    "description": "API overview",
                },
                {
                    "title": "Notification",
                    "url": "https://developers.doku.com/notification.md",
                    "description": "",
                },
            ],
        )

    def test_parse_index_deduplicates_urls(self):
        content = """- [First](https://docs.doku.com/a.md)
- [Duplicate title](https://docs.doku.com/a.md)
"""
        items = parse_index(content)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["title"], "First")

    def test_compare_links_detects_added_removed_and_metadata_change(self):
        old = [
            {"title": "Old page", "url": "https://docs.doku.com/old.md", "description": ""},
            {"title": "Keep", "url": "https://docs.doku.com/keep.md", "description": "old description"},
        ]
        new = [
            {"title": "Keep", "url": "https://docs.doku.com/keep.md", "description": "new description"},
            {"title": "New page", "url": "https://docs.doku.com/new.md", "description": ""},
        ]
        diff = compare_links(old, new)
        self.assertEqual([x["url"] for x in diff["added"]], ["https://docs.doku.com/new.md"])
        self.assertEqual([x["url"] for x in diff["removed"]], ["https://docs.doku.com/old.md"])
        self.assertEqual(len(diff["changed"]), 1)
        self.assertEqual(diff["changed"][0]["after"]["description"], "new description")


if __name__ == "__main__":
    unittest.main()
