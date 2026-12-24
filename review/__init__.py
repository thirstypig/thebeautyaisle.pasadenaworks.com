"""Review feature for The Beauty Aisle staging copy: Nodding (since 2026-12-24).

Self-contained module. Code outside review/ uses only the names in __all__:

    review.head_tags(path, product_ids)          -> HTML to inject before </head>
    review.copy_assets(out_dir, pages, product_ids)
        -> writes /review/ into the site: a short page saying feedback lives in the
           Feedback tab (the old all-comments page, kept so old links don't 404).

Every page gets Nodding's hiding line, which keeps the page blank until Nodding confirms a
signed-in reviewer, and Nodding's tag, which draws the sign-in screen and then the Feedback
tab. Reviewers are managed in Nodding's admin (site key "thebeautyaisle"). This replaces the
old panel, pins and shared-word screen; the old comment Worker (worker/) is kept read-only for
two weeks, then the owner decides about deleting it.

Boundary (enforced by tests/test_boundary.py): code outside review/ may use only the names in
__all__, may not import review submodules, and may not mention Nodding or the Feedback tab.
"""
import os, shutil

__all__ = ["head_tags", "copy_assets"]

SITE_KEY = "thebeautyaisle"
NODDING = "https://nodding.pasadenaworks.com"
# One line of CSS: the page stays hidden until Nodding sets data-nodding-unlocked on <html>.
HIDE = '<style id="nodding-signin-gate">html:not([data-nodding-unlocked]) body{visibility:hidden!important}</style>'
TAG = f'<script src="{NODDING}/v1/nodding.js" data-site="{SITE_KEY}" defer></script>'


def head_tags(path, product_ids=None):
    return f"{HIDE}\n{TAG}\n"


POINTER = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Feedback · The Beauty Aisle staging</title>
__HEAD__<style>body{font:17px/1.6 system-ui,-apple-system,sans-serif;max-width:60ch;margin:48px auto;padding:0 20px}</style>
</head>
<body>
<h1>Feedback has moved</h1>
<p>Comments and pins now live in the <strong>Feedback</strong> tab at the edge of every page.
Open any page, press <strong>Feedback</strong>, and you'll see what's been said there.</p>
<p><a href="/">Go to the home page</a></p>
</body>
</html>
"""


def copy_assets(out_dir, pages, product_ids=None):
    # Start clean: the build never empties site/, so this removes the old panel's files.
    dst = os.path.join(out_dir, "review")
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(dst)
    with open(os.path.join(dst, "index.html"), "w", encoding="utf-8") as f:
        f.write(POINTER.replace("__HEAD__", head_tags("/review/")))
