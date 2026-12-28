# STATUS: thebeautyaisle.pasadenaworks.com

**Retired 2026-12-28.** This repo used to publish a daily copy of the Shopify store for review. Reviews now
happen on the store itself, https://thebeautyaisle.co, through Nodding (site key `thebeautyaisle`), so
https://thebeautyaisle.pasadenaworks.com is one page that links there.

Why: the copy loaded its styling and scripts from karmart.shop. That address expired and is parked, so
whoever controls it could have run code on the copy. The daily refresh had also failed since
2026-12-25. Don't bring the copy back without removing every karmart.shop address.

- `site/`: the linking page. A push to `main` publishes it.
- `review/worker/`: source of the old comments Worker `karmart-review`, read-only since 2026-12-24.
  The owner decides about deleting it; never delete it or its KV without that.
- The copy's 73 pages and `build.py` are in the git history (last commit with them: b6afe46).
