# WordPress build (Astra child theme)

Chris asked for Astra instead of Divi (2026-12-05). This folder turns `v2/index.html` into a WordPress site:

- `apana-astra-child/` — child theme of Astra. Every page uses `apana-page.php`: the v2 strip, header, footer and call bar around the page's own content. Astra's CSS is kept off these pages so the design renders exactly as v2. Posts still use Astra.
- `pages.json` — the 22 pages (slug, title, content). Each page body is one Custom HTML block holding that page's `<main>`. Guides and legal pages are pre-rendered to plain HTML so search engines can read them.
- `tools/build.js` — regenerates both from `v2/index.html`: `node tools/build.js v2/index.html out/apana-astra-child`. `tools/assemble.py` + `tools/check.js` build a local static copy and check every page for script errors.

Hash links (`#turning-65`) become real addresses (`/turning-65/`); `#plan-review` is `/medicare-plan-review/`, `#privacy` is `/privacy-policy/`, `#terms` is `/terms-and-conditions/`.

Tested 2026-12-05: all 22 pages load with no script errors, and home, a guide, contact and privacy render pixel-identical to v2 at 1280 and 390 px wide.

Forms (1.1.0): every form posts to WordPress (`inc/leads.php`). Each submission is saved under Leads (private), emailed to the office, and sent to Salesforce Web-to-Lead once an Org ID is entered in Settings > Apana leads. A lead assignment rule in Salesforce routes it to the work queue. Hidden fields: page, landing page, referrer, UTM and click IDs, consent yes/no with the exact consent text. Honeypot + per-IP limit against spam. The theme folder is hand-written PHP plus generated `assets/` and `parts/`; `tools/build.js` regenerates only the generated parts.

Not done yet: redirects from old URLs.
