# thebeautyaisle.pasadenaworks.com: The Beauty Aisle staging copy for review

(Renamed from karmart.pasadenaworks.com on 2026-12-24; the old address redirects here.)

Static copy of the live store (karmart.shop) with Nodding's Feedback tab (page comments and
click-to-place pins) so the team can review copy and request changes.

- `build.py`: fetches every live page and writes `site/` (73 pages: home, 15 collection pages
  incl. pagination, 54 products, contact, privacy). Run `python3 build.py --refresh` to re-sync
  with the live store after changes are **published** in Shopify.
- `review/`: the self-contained review feature. It adds Nodding's hiding line and tag to every page
  (Nodding site key `thebeautyaisle`). `review/worker/` is the old comment Worker, kept read-only
  for two weeks after the move, then the owner decides about deleting it.
- `site/`: what GitHub Pages serves (CNAME = thebeautyaisle.pasadenaworks.com, noindex, robots Disallow).

Every page stays hidden until a reviewer signs in with Nodding (an emailed link). Reviewers are
added in Nodding's admin (nodding.pasadenaworks.com/admin → Sites → The Beauty Aisle → Reviewers).

Cart, checkout, account and contact forms are disabled in staging. Theme CSS/JS and images load
from karmart.shop / cdn.shopify.com, so staging looks exactly like the live theme.

Deploy: push to `main`; `.github/workflows/pages.yml` publishes `site/` to GitHub Pages.
The workflow also re-syncs from the live store daily and on "Run workflow".
Once a fix is live on the store, resolve the comment in Nodding's admin Inbox with a note such as
"Fixed on Shopify Dec 28": it leaves the page and stays in the Inbox's Resolved list.

See `CLAUDE.md` for rebuild, deploy and review details.
