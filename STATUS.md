# STATUS — thebeautyaisle.pasadenaworks.com (was karmart.pasadenaworks.com)

**Last updated:** 2026-12-24

## One-line description
Staging copy of the Shopify store (karmart.shop), now branded The Beauty Aisle, where the team leaves
comments and pins on pages to request copy and design changes. Every page sits behind Nodding's sign-in.

## Scope / positioning
For the KARMART team (internal reviewers) and the owner, who makes the fixes in Shopify. It is a
review tool, NOT a store: cart, checkout, accounts and forms are disabled, search engines are
blocked, and it is not a development theme. It shows the live theme by default; it can show one
unpublished theme instead.

## Stack & hosting
- Static HTML scraped from the public storefront by `build.py` (Python, no dependencies).
- Theme CSS, JS and images load from karmart.shop / cdn.shopify.com.
- Review feature: `review/`, an isolated module that adds Nodding's hiding line and tag to every page
  (Nodding site key `thebeautyaisle`; comments, pins, reviewers and the daily digest live in Nodding).
- Old comments Worker `karmart-review` + KV `karmart-review-COMMENTS`: retired 2026-12-24 (0 comments),
  read-only for two weeks, then the owner decides about deleting.
- Hosting: GitHub Pages via GitHub Actions. It deploys on push, re-syncs daily at 13:00 UTC, and
  re-syncs on "Run workflow". HTTPS is enforced.

## URLs
- Staging: https://thebeautyaisle.pasadenaworks.com (reviewers sign in with Nodding's emailed link)
- Old address: https://karmart.pasadenaworks.com, 301-redirects to the new one (Cloudflare rule)
- Feedback admin: https://nodding.pasadenaworks.com/admin (Sites → The Beauty Aisle)
- Live store: https://karmart.shop
- Repo: github.com/thirstypig/thebeautyaisle.pasadenaworks.com (renamed; the old name forwards)

## Shipped (last 60 days)
- 2026-12-24: Renamed to thebeautyaisle.pasadenaworks.com (new DNS record, GitHub Pages domain and
  repo name; old address redirects). Review moved to Nodding: every page behind Nodding's sign-in, the
  old panel, pins, passphrase screen and its committed hash removed; `/review/` is now a pointer page.
- 2026-11-30: Own Worker and KV (moved off VIPOK's); feature-module boundary enforced by tests in CI.
- 2026-12-01:
  - Reviewer names; the `/review/` all-feedback page; page-title panel header.
  - Daily re-sync; deterministic builds, so re-syncs only commit when the store actually changed.
  - Passphrase gate on all pages and `/review/`.
  - "How to give feedback" instructions in the panel.
  - Addressed workflow: the admin marks a comment addressed with its fix date; it leaves the page
    and stays on `/review/` with both dates.
  - Phone fixes (pin placement, iOS zoom, banner height, tab size).
  - Optional unpublished-theme preview (off).
  - Actions versions bumped.

## In progress
Nothing.

## Open bugs / known issues
- Not yet tested on a real iPhone (tested at phone size in a desktop browser).
- One GitHub Pages deploy failed on 2026-12-01 ("artifact not found"), most likely a one-off on
  GitHub's side. Later deploys passed.

## Next phases (in order)
1. Owner adds the team as reviewers in Nodding's admin, then sends them the link.
2. Owner checks on a real phone.
3. 2027-01-07: owner decides about deleting the old `karmart-review` Worker.
4. When a theme draft needs review: set `THEME_ID` in `build.py`.

## Decisions changed recently
- Renamed to The Beauty Aisle / thebeautyaisle.pasadenaworks.com, old address redirected (2026-12-24, owner).
- Review moved to Nodding with its email sign-in, replacing the passphrase gate (2026-12-24, owner).
- Access changed from "anyone with the link" to "passphrase gate" (2026-12-01, owner request).
- Staging stays on the live theme; draft preview is built but off (2026-12-01).
