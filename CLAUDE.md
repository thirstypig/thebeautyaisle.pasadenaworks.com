# thebeautyaisle.pasadenaworks.com (was karmart.pasadenaworks.com)

Static staging copy of the **live** Shopify store (karmart.shop) for team copy review, with
Nodding's Feedback tab (page comments + click-to-place pins). Renamed from karmart.pasadenaworks.com
to thebeautyaisle.pasadenaworks.com on 2026-12-24 (owner's rebrand); a Cloudflare redirect rule sends
the old address to the new one, and GitHub forwards the old repo name.

## Staging mirrors the LIVE store

`build.py` scrapes the public storefront at karmart.shop. It does **not** see unpublished
themes, theme drafts, or unpublished products. A copy or theme change appears on staging only
after it is **published in Shopify** and the site is rebuilt. The Shopify MCP is not used by the
build (it only works inside a Claude session); the public storefront is the source of truth.

## Previewing an unpublished theme (optional)

Set `THEME_ID` in `build.py` (or env `STAGING_THEME_ID`) to a theme's ID to copy that
**unpublished** theme instead of the live one; the banner then names it. Empty (default) = live.
IDs: Shopify admin → Online Store → Themes (the number in a theme's Preview URL), or the Shopify MCP
`themes` query. Works anonymously: one `?preview_theme_id=` request sets a preview cookie, then every
page is fetched with it; the build checks each page's theme ID and stops rather than ship the wrong
theme. Only theme files and theme-editor text differ: products, prices and descriptions are shared
by all themes, so they are always the live ones. Commit the `THEME_ID` change so CI and local agree.

## Current status

On Nodding since 2026-12-24: every page behind Nodding's sign-in, Feedback tab and pins from Nodding,
daily re-sync. Renamed to thebeautyaisle.pasadenaworks.com the same day.
Theme: **live** (owner's choice 2026-12-01; switch `THEME_ID` when a draft needs review).
Waiting on the owner: adding the team as reviewers in Nodding's admin; a real-iPhone check.
Email alerts are Nodding's daily digest; comments are resolved in Nodding's admin Inbox.

## Traps (learned the hard way)

- **The theme hides `div:empty` on phones.** Any empty overlay container collapses to 0 px and
  breaks position math (pins). Overlay containers need `display:block!important`.
- **Shopify varies per fetch:** per-request ids, the analytics beacon, which tags share a line, and
  how many stripped tags appear. Strip them in `STRIP_VOLATILE` and collapse blank runs in `<head>`,
  or the daily job commits all 73 pages. Check: two `--refresh` builds must be identical, and a CI
  "Run workflow" must log "Live store unchanged".
- **`?preview_theme_id=` answers 302/500**; only the cookie it sets matters. The theme marker
  (`Shopify.theme = {...}`) is stripped from output, so verify on the raw fetch, as `get()` does.
- **Never re-run an old failed deploy**: it republishes that commit's `site/` over newer work.
- **Shell chains:** `cmd | tail` hides a failing test's exit code. Use `set -o pipefail` before
  any test-then-push chain.

## Rebuild

```sh
python3 build.py --refresh   # re-download every page from karmart.shop, write site/
python3 build.py             # rebuild from .cache/ (offline, fast)
```

Output: `site/` (73 pages + `manifest.json` listing path, file and title for each page).
Two builds of an unchanged store are byte-identical (per-request Shopify IDs and the analytics
beacon are stripped), so a diff in `site/` means the live store changed. Fetches retry on
Shopify's HTTP 429 throttling.
**Nodding's sign-in covers every page** (since 2026-12-24). Each page carries Nodding's hiding line
and tag (from `review.head_tags`), so it stays blank until Nodding confirms a signed-in reviewer.
There is no passphrase any more; reviewers are added in Nodding's admin (site key `thebeautyaisle`).
The Nodding site's **Sign-in gate** setting must stay on: with it off, the page would open for anyone.

Local test: `python3 -m http.server 8765 -d site` → http://localhost:8765 (on Nodding's address list for this site).

## Deploy

- **Site:** push to `main`. `.github/workflows/pages.yml` uploads `site/` to GitHub Pages.
- **Automatic re-sync:** the same workflow runs daily at 13:00 UTC, and on "Run workflow" in the
  Actions tab. Those runs do `build.py --refresh`, run the tests, commit `site/` if the live store
  changed, and deploy. A push deploys `site/` exactly as committed (no rebuild).
  Custom domain `thebeautyaisle.pasadenaworks.com` (CNAME → thirstypig.github.io, DNS only), HTTPS enforced.
  The old `karmart.pasadenaworks.com` record is proxied by Cloudflare and 301-redirects to it (zone redirect rule).
  `site/` is committed, so always rebuild before pushing.
- **Old Worker** (`review/worker/`, retired 2026-12-24): read-only, kept two weeks, then the owner
  decides about deleting it. Never delete it or its KV namespace without the owner's decision.

## Feature module isolation

Follows the pattern in bahtzang-trader `docs/solutions/integration-issues/feature-module-isolation-pattern.md`
and tabledrop ADR-001: a feature lives in one folder, host code touches it through a small public
API, and the boundary is enforced by a test rather than by convention.

The review/comments feature is `review/`. Host code (`build.py`) may use only `review.__all__`:
`head_tags(path, product_ids)` and `copy_assets(out_dir, pages, product_ids)`. It may not
import review submodules or mention the Worker URL, the browser scripts, or panel wording.
`review/tests/test_boundary.py` enforces this and runs in CI before every deploy. If it fails,
move the logic into `review/`; don't widen the allowlist casually.

Deleting the feature = delete `review/`, the `import review` line, and the two calls.

```
review/
  __init__.py      public API: Nodding's hiding line + tag for every page, and the /review/ pointer page
  tests/           boundary, every built page covered and carrying Nodding, nothing of the old lock left
  worker/          old Cloudflare Worker "karmart-review" (retired, read-only; src/, test/, wrangler.toml)
```

## Test

```sh
python3 -m unittest discover -s review/tests -t .
node --test review/worker/test/*.js
```

## Where comments are stored

- **Nodding** (since 2026-12-24): nodding.pasadenaworks.com, site key `thebeautyaisle`. Comments,
  pins and reviewers are in Nodding's admin; the daily digest covers this site unless its Daily
  digest switch is off. "Addressed on Shopify" is now **Resolve** in the admin Inbox with a note
  such as "Fixed on Shopify Dec 28".
- `/review/` is a short page saying feedback now lives in the Feedback tab (kept so old links work).
- The old Worker `karmart-review` and KV `karmart-review-COMMENTS` held 0 comments at the move
  (checked 2026-12-24). They stay up read-only for two weeks; only the owner decides about deleting.

## Status file

STATUS.md is read by Jimmy's claude.ai assistant as the source of truth. Whenever a change affects
scope, stack, hosting, URLs, shipped features, open bugs, or next phases, update the relevant
STATUS.md section and the Last updated date in the SAME commit as the change. Never leave STATUS.md
stale after a push.
