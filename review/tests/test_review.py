"""Review feature, now Nodding (2026-12-24): every page gets Nodding's hiding line and tag, and
the old panel, passphrase screen and comment Worker address are gone from what's published."""
import os, re, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import review  # noqa: E402

HIDE = '<style id="nodding-signin-gate">html:not([data-nodding-unlocked]) body{visibility:hidden!important}</style>'
TAG = '<script src="https://nodding.pasadenaworks.com/v1/nodding.js" data-site="thebeautyaisle" defer></script>'
OLD = re.compile(r"workers\.dev|KARMART_REVIEW|overlay\.js|gate\.js|GATE_HASH|passphrase|crypto\.subtle", re.I)
PAGES = [{"path": "/", "file": "index.html", "title": "KARMART"},
         {"path": "/products/x", "file": "products/x.html", "title": "X – KARMART"}]


class HeadTags(unittest.TestCase):
    def test_every_page_gets_the_hiding_line_then_nodding(self):
        for path in ("/", "/products/x", "/collections/all?page=2"):
            tags = review.head_tags(path, {})
            self.assertIn(HIDE, tags)
            self.assertIn(TAG, tags)
            self.assertLess(tags.index(HIDE), tags.index(TAG))
            self.assertIsNone(OLD.search(tags))


class Assets(unittest.TestCase):
    def test_review_page_points_to_the_feedback_tab_and_is_covered_too(self):
        with tempfile.TemporaryDirectory() as out:
            review.copy_assets(out, PAGES, {})
            page = open(os.path.join(out, "review", "index.html"), encoding="utf-8").read()
            self.assertIn(HIDE, page)
            self.assertIn(TAG, page)
            self.assertIn("Feedback", page)
            self.assertIn('name="robots" content="noindex', page)
            self.assertIsNone(OLD.search(page))

    def test_old_files_are_removed_from_the_output(self):
        with tempfile.TemporaryDirectory() as out:
            old = os.path.join(out, "review")
            os.makedirs(old)
            for f in ("gate.js", "overlay.js", "threads.json"):
                open(os.path.join(old, f), "w").write("old")
            review.copy_assets(out, PAGES, {})
            self.assertEqual(sorted(os.listdir(old)), ["index.html"])

    def test_the_module_carries_nothing_of_the_old_lock(self):
        src = open(os.path.join(ROOT, "review", "__init__.py"), encoding="utf-8").read()
        self.assertIsNone(OLD.search(src))
        for f in ("gate.js", "overlay.js", "all.html"):
            self.assertFalse(os.path.exists(os.path.join(ROOT, "review", f)), f"review/{f} should be gone")


class BuiltSite(unittest.TestCase):
    """The committed site/ (rebuilt daily): every page is covered and carries Nodding."""
    def test_every_built_page_has_the_hiding_line_and_nodding(self):
        site = os.path.join(ROOT, "site")
        # 404.html is the build's own "not part of the staging copy" note: no store content to cover.
        pages = [os.path.join(d, f) for d, _, fs in os.walk(site) for f in fs if f.endswith(".html") and f != "404.html"]
        self.assertGreater(len(pages), 50)
        for p in pages:
            html = open(p, encoding="utf-8").read()
            rel = os.path.relpath(p, site)
            self.assertIn(HIDE, html, rel)
            self.assertIn(TAG, html, rel)
            self.assertIsNone(OLD.search(html), rel)
        for f in ("gate.js", "overlay.js", "threads.json"):
            self.assertFalse(os.path.exists(os.path.join(site, "review", f)), f"site/review/{f} should be gone")


if __name__ == "__main__":
    unittest.main()
