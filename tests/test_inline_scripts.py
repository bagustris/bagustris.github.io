"""Inline scripts must survive `layout: compress`, which joins all lines. Needs no Docker.

A `//` comment would then comment out everything after it, so only `/* */` is allowed.
"""
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)


class InlineScripts(unittest.TestCase):
    def test_no_line_comments(self):
        files = [p for d in ("_includes", "_layouts", "_pages", "ja") for p in (REPO / d).rglob("*") if p.suffix in (".html", ".md")]
        self.assertTrue(files)
        for path in files:
            for script in SCRIPT.findall(path.read_text(encoding="utf-8")):
                bad = [line.strip() for line in script.splitlines() if re.search(r"(^|[\s;{}])//", line)]
                self.assertEqual(bad, [], f"{path.relative_to(REPO)}: use /* */ instead of //")


if __name__ == "__main__":
    unittest.main()
