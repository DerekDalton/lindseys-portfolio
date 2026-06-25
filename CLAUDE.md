# Lindsey's Portfolio — Project Context

## What this is

A photography portfolio site for Lindsey, a **commercial / product photographer**.
Built the same way as `personal/trm-website`: a single static `index.html` with inline
CSS/JS, no framework and no build step. Optimized assets live in `assets/`.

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

Build step: downscale + convert to `.webp` (target ~1600px long edge, plus smaller
thumbnails for the gallery grid). Do NOT ship the raw JPEGs.

## Audience & positioning

- **Audience:** B2B — marketing/brand managers and creative directors at consumer brands,
  agencies, and e-commerce companies.
- **Not local** — clients are national/global, so no local SEO (no LocalBusiness schema,
  no city-targeting). TODO: confirm Lindsey's name, tagline, and client list.

## Planned sections

1. Hero — name + one-line positioning
2. Selected work — case-study style galleries grouped by brand/project
3. Client logos — "trusted by" credibility bar
4. Services — product / e-comm / lifestyle, plus how engagements work
5. About — short bio
6. Contact — quote-request CTA (email / form / Calendly)

## Design direction

Minimalist editorial: white background, thin sans-serif type, image-forward, generous
whitespace. Let the photography carry the page. Lean on the `minimalist-ui`,
`high-end-visual-design`, and `design-taste-frontend` skills.

## Conventions

- Static single-file site — no framework, no `package.json`, no build step.
- Images: export to optimized `.webp` (use the `image` + `seo-images` skills). Always set
  descriptive `alt` text — it doubles as image SEO for a photo-heavy site.
- SEO: `robots.txt` + `sitemap.xml` in root; structured data in `<head>` (use `schema` —
  Person/Organization + ImageObject, not LocalBusiness).
- Conventional commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`).

## Open items before building `index.html`

- [x] Photos (final selects) dropped into `assets/NOW/`
- [x] Lindsey's full name + one-line positioning
- [x] Short bio + contact method (daltondesignandphoto@gmail.com)
- [x] Domain (daltondesignandphoto.com)
- [ ] Client attribution: OK to name "NOW Foods" / use the logo publicly, or keep
      galleries generic ("Supplements," "Food," etc.)?
- [ ] Deploy target (GitHub Pages / Vercel / Netlify)

## Skills

Design skills are vendored in `.agents/skills/` (tracked in `skills-lock.json`, mirrored
from `personal/trm-website`). SEO/image skills are copied from the global store. All are
symlinked into `.claude/skills/` so Claude Code can discover them.
