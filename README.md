# netriq-website

Public product website for **NetrIQ** — `https://netriq.ai` and `https://www.netriq.ai`.

Hand-written static HTML / CSS / vanilla JS. No build step, no framework.

## Pages

- `/` — landing
- `/platform.html` — what NetrIQ does today (shipping features only)
- `/verticals.html` — vertical fit (gated communities, hospitals, schools, retail, hospitality, malls, fleet, IT offices, SMB)
- `/why-netriq.html` — differentiation, tier model, get-a-quote
- `/contact.html` — contact form (formsubmit.co with mailto fallback)
- `/ai-for-existing-cctv.html`, `/hsrp-number-plate-recognition.html`, `/remote-cctv-without-public-ip.html`, `/on-premise-vms.html` — one page per buyer question
- `/gated-community-cctv.html`, `/hospital-cctv.html`, `/school-cctv.html`, `/retail-cctv.html`, `/office-cctv.html` — one page per type of site
- `/404.html` — friendly fallback

## Local preview

```sh
./serve            # http://localhost:8000, auto-opens browser
./serve 9000       # custom port

# or via Docker
docker compose up --build      # http://localhost:8000
docker compose down            # stop
```

## Deployment

Served via **GitHub Pages** from the `main` branch root, custom domain `netriq.ai` (apex + `www`). DNS is managed in Cloudflare with the proxy off (grey-cloud) so Pages can issue its Let's Encrypt cert.

To deploy: merge to `main`. Pages picks up the change on the next build (~30–60 s).

## Contact form

The form posts to a hosted form-relay (`formsubmit.co`) which delivers submissions to a NetrIQ team alias. On any backend failure, the form falls back to a `mailto:` link populated with all field values so a deliverable message is always produced.

Recipient mapping is configured on Cloudflare Email Routing and on the form-relay account. No recipient email addresses appear in this repo's source.

## Screenshots

Product screenshots live in `assets/img/` and are PII-clean — face regions on customer-bearing surfaces are mosaic-redacted via `scripts/face_blur.py`. The allowlist is enforced by `scripts/sync-screenshots.sh` (used by the weekly `sync-screenshots.yml` GitHub Action).

## SEO & LLM-agent visibility

Every indexable page carries canonical, Open Graph, Twitter-card and `robots` meta plus inline JSON-LD structured data (`Organization` + `WebSite` on home, `SoftwareApplication` on platform, `FAQPage` on why-netriq, `BreadcrumbList`/`ItemList`/`ContactPage` as appropriate). The `og:image` cards live in `assets/og/` (regenerate with the PIL snippet in git history). LLM agents are served `/llms.txt` (curated) and `/llms-full.txt` (full distilled content); `robots.txt` explicitly welcomes AI crawlers and `sitemap.xml` carries `<lastmod>`.

`scripts/seo_check.py` validates all of the above. Run it before pushing:

```sh
python3 scripts/seo_check.py --root .            # validate the files in this repo
python3 scripts/seo_check.py --url https://netriq.ai --psi   # validate the live site + PageSpeed
```

When you add a page, add it to `sitemap.xml`, `llms.txt`, the footer on every page and `PAGES` in `scripts/seo_check.py`. The check fails on broken links or anchors, a page nothing links to, a missing or second `<h1>`, and titles that would be cut off in results.

After a change is live, run `python3 scripts/indexnow.py` to tell Bing. Google needs the sitemap in Search Console.

Full analysis, the live portals we measure against (Search Console, Bing, Rich Results, PageSpeed, OG debuggers, AI answer engines) and target thresholds: `docs/seo-llm-visibility-analysis-2026-05-31.md`.

**Owner setup still pending:** paste Google Search Console + Bing verification tokens (placeholder `<meta>` tags are in `index.html`) and add the matching DNS TXT records in Cloudflare, then submit `sitemap.xml` in both consoles.

## Workflows

- `.github/workflows/sync-screenshots.yml` — weekly auto-refresh of allowlisted screenshots from the internal `business` repo. Opens a PR; never pushes to `main` directly so a human eyeballs the diff.
- `.github/workflows/seo-check.yml` — runs `scripts/seo_check.py` on every PR (validates the static files) and weekly against the live site (with PageSpeed/Core Web Vitals); uploads the report as an artifact.
