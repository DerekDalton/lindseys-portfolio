# Dalton Design & Photo

Portfolio site for **Lindsey Dalton** — commercial & product photographer and graphic
designer. Live at [daltondesignandphoto.com](https://daltondesignandphoto.com).

A small static **multi-page** site — hand-edited HTML, no framework, no runtime build.
All pages share one stylesheet and one script. The layout mirrors
[timimbo.com](https://www.timimbo.com/): the home page is a category index (one cover
image per product line) that links into per-category gallery pages.

## Structure

```
lindseys-portfolio/
├── index.html              # Home — centered hero + category-index of covers
├── now-foods.html          # Gallery pages, one per product line
├── now-supplements.html
├── protocol.html
├── now-solutions.html
├── now-pets.html
├── now-sports.html
├── about.html              # Bio + services
├── contact.html            # Quote-request CTA
├── robots.txt              # SEO
├── sitemap.xml             # SEO
├── _headers                # Cloudflare Pages caching + security headers
├── assets/
│   ├── css/site.css        # Shared styles for every page
│   ├── js/site.js          # Shared behavior (nav, reveal, lightbox)
│   ├── favicon.svg, favicon-32.png, apple-touch-icon.png, og.jpg
│   ├── NOW/                # Raw source photos — GITIGNORED, local only (~500 MB)
│   └── img/<gallery>/      # Optimized .webp shipped to the web (~13 MB)
├── scripts/
│   └── optimize_images.py  # assets/NOW/*  ->  assets/img/*.webp
└── CLAUDE.md               # Project context for Claude Code
```

## Local preview

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Use a server (not `file://`) so the root-relative links (`href="/"`) and shared assets
resolve the way they do in production.

## Editing the site

The HTML is hand-edited — open the file and change it directly.

- **Copy / layout / styling** — edit the relevant `.html` page, or the shared
  `assets/css/site.css` / `assets/js/site.js`. The header, footer, and lightbox markup are
  duplicated across pages, so keep them in sync.
- **Add or replace photos**
  1. Drop new shots into the relevant `assets/NOW/<Category>/` folder (kept local, not in git).
  2. Optimize them: `python3 scripts/optimize_images.py` (downscale + convert to WebP,
     writing one `-full.webp` per image into `assets/img/<gallery>/`; the grid, covers,
     and lightbox all use this single size).
  3. Add a `<figure class="tile">` for each new image to the matching gallery page, and
     commit the new `assets/img/` files alongside it.

Brand assets (`favicon.*`, `apple-touch-icon.png`, `og.jpg`) are static files in `assets/`.

### Requirements

- Python 3 with [Pillow](https://python-pillow.org/) (`pip install Pillow`) — handles
  resizing, EXIF auto-orientation, and WebP output. Only needed to optimize new photos.

## Galleries

Work is organized into six NOW Health Group product lines:
`now-foods`, `now-supplements`, `protocol`, `now-solutions`, `now-pets`, `now-sports`.
Each has its own gallery page; the home page links to all six via cover tiles.

## Deploy — Cloudflare Pages

Cloudflare Pages project **`lindseys-portfolio`**, connected to this GitHub repo.

| Branch | Deploys to |
|---|---|
| `main` (production) | **daltondesignandphoto.com** + `lindseys-portfolio.pages.dev` |
| `dev` (staging) | `dev.lindseys-portfolio.pages.dev` |
| any other branch | a per-commit preview URL |

So **`main` is live** — do day-to-day work on `dev`, preview it at the staging URL, then
merge into `main` to release. Every push auto-deploys the matching environment.

Build settings: Framework preset **None**, Build command *(empty)*, Output directory `/`.

**Domain:** registered at GoDaddy, DNS delegated to Cloudflare (nameservers point at
Cloudflare). `daltondesignandphoto.com` (apex) and `www` are attached under the Pages
project's **Custom domains** tab; a redirect rule sends `www` → apex (the canonical host).

## Conventions

- Static multi-page site — no framework, no `package.json`, no serve-time build.
- Ship only optimized `.webp`; never commit the raw `assets/NOW/` source.
- Conventional commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`).
