# Lindsey's Portfolio — Project Context

## What this is

A photography portfolio site for Lindsey, a **commercial / product photographer**.
A small static multi-page site — no framework and no build step. All pages share one
stylesheet and one script (`assets/css/site.css`, `assets/js/site.js`). Optimized assets
live in `assets/`. Layout mirrors [timimbo.com](https://www.timimbo.com/): the home page
is a category index (one cover image per product line) that links into per-category
gallery pages, with About and Contact on their own pages.

## Goal

Convert brand/agency visitors into project inquiries. The site is sales collateral, not a
blog — the primary CTA is "request a quote / inquire."

## Brand facts

- **Name:** Lindsey Dalton
- **Business:** Dalton Design & Photo
- **Domain:** daltondesignandphoto.com
- **Contact email:** daltondesignandphoto@gmail.com
- **Positioning (hero tagline):** "Product photography with a designer's eye — for health,
  wellness, and food brands."
- **Bio:** Lindsey Dalton is a commercial photographer and graphic designer with over a
  decade of experience making products look their best. Through Dalton Design & Photo, she
  shoots and styles clean, appetizing product imagery for health, wellness, and food
  brands — supplements, sports nutrition, everyday foods, and pet care. A design background
  means every frame is composed with its destination in mind: packaging, online storefronts,
  paid ads, and social. The result is a cohesive, ready-to-use image library brands can put
  straight to work.

## Assets

Raw exports live in `assets/NOW/` (~60 images, 2–24 MB each, up to 6000×4000). They are
NOW Foods product lines, organized into six galleries:

| Folder      | Gallery                     | ~Count |
|-------------|-----------------------------|--------|
| `Foods`     | NOW Foods                   | 12     |
| `Supps`     | Supplements                 | 11     |
| `Protocol`  | Protocol for Life Balance   | 12     |
| `Solutions` | NOW Solutions (oils / care) | 10     |
| `Pets`      | NOW Pets                    | 10     |
| `Sports`    | NOW Sports                  | 5      |

Build step: downscale + convert to `.webp` (single size, ~1600px long edge, quality 90).
The gallery grid, covers, and lightbox all use this one `-full.webp` per image — the
browser downscales it for the grid, which reads cleaner than a separately-compressed
thumbnail. Do NOT ship the raw JPEGs.

## Audience & positioning

- **Audience:** B2B — marketing/brand managers and creative directors at consumer brands,
  agencies, and e-commerce companies.
- **Not local** — clients are national/global, so no local SEO (no LocalBusiness schema,
  no city-targeting).

## Pages

- **Home (`index.html`)** — centered hero (name + tagline "Photography with a designer's
  eye") + a category index: a
  3-column grid of six covers (one representative image per product line). Covers show
  image-only at rest; name/blurb/photo-count overlay on hover/focus (always shown on
  touch). Each cover links to its gallery page. No lightbox here.
- **Gallery pages** — one per product line: `now-foods.html`, `now-supplements.html`,
  `protocol.html`, `now-solutions.html`, `now-pets.html`, `now-sports.html`. Each has a
  breadcrumb + title + that line's full masonry grid (lightbox on click) + prev/next
  category nav. Tile data was lifted from the original grouped galleries.
- **About (`about.html`)** — page hero, bio + portrait image, and the Services block
  (Product & Studio / Lifestyle & Styling / Creative & Design), then a quote CTA.
- **Contact (`contact.html`)** — centered quote-request CTA with a prefilled `mailto:`.

The Clients / "trusted by" section was removed. Nav is **Work · About · Contact**
(gallery pages count as "Work"). To swap a cover, edit the one `<img>` in the matching
`.cover` block in `index.html`.

## Design direction

Minimalist editorial: white background, thin sans-serif type, image-forward, generous
whitespace. Let the photography carry the page. Lean on the `minimalist-ui`,
`high-end-visual-design`, and `design-taste-frontend` skills.

## Conventions

- Static multi-page site — no framework, no `package.json`, no build step. Shared
  styles/behavior live in `assets/css/site.css` and `assets/js/site.js`; the header,
  footer, and lightbox markup are duplicated across every page (keep them in sync). The
  six gallery pages are generated from the original grouped galleries — regenerate rather
  than hand-edit if their tile sets change.
- Images: export to optimized `.webp` (use the `image` + `seo-images` skills). Always set
  descriptive `alt` text — it doubles as image SEO for a photo-heavy site.
- SEO: `robots.txt` + `sitemap.xml` in root; structured data in `<head>` (use `schema` —
  Person/Organization + ImageObject, not LocalBusiness).
- Conventional commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`).

## Open items

- [x] Photos (final selects) dropped into `assets/NOW/`
- [x] Lindsey's full name + one-line positioning
- [x] Short bio + contact method (daltondesignandphoto@gmail.com)
- [x] Domain (daltondesignandphoto.com)
- [x] Deploy target — Cloudflare Pages (see `_headers`)
- [ ] Client attribution: OK to name "NOW Foods" publicly? The dedicated Clients section
      is gone, but the brand is still named in image `alt` text. Scrub the alt text to
      generic descriptions if attribution isn't cleared.
- [x] Replace the About portrait — now a real headshot at
      `assets/img/about/lindsey-dalton.webp` (raw source `assets/headshot-2.jpg`, gitignored).

## Skills

Design skills are vendored in `.agents/skills/` (tracked in `skills-lock.json`, mirrored
from `personal/trm-website`). SEO/image skills are copied from the global store. All are
symlinked into `.claude/skills/` so Claude Code can discover them.
