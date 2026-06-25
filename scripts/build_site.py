#!/usr/bin/env python3
"""Generate index.html (+ brand assets) for Dalton Design & Photo.

Single static page, inline CSS/JS, no runtime build. Re-run after adding images:
    python3 scripts/optimize_images.py && python3 scripts/build_site.py
"""
import html
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(ROOT, "assets", "img")

SITE_URL = "https://daltondesignandphoto.com"
EMAIL = "daltondesignandphoto@gmail.com"
YEAR = 2026

INK = "#16130f"
PAPER = "#faf8f5"

# slug, gallery title, blurb, alt base
GALLERIES = [
    ("now-foods", "NOW Foods", "Whole foods, nuts, and pantry staples.",
     "NOW Foods whole-food product photography by Lindsey Dalton"),
    ("now-supplements", "Supplements", "Vitamins and everyday wellness.",
     "NOW supplement bottle product photography by Lindsey Dalton"),
    ("protocol", "Protocol for Life Balance", "Practitioner-grade formulas.",
     "Protocol for Life Balance supplement photography by Lindsey Dalton"),
    ("now-solutions", "NOW Solutions", "Essential oils and personal care.",
     "NOW Solutions essential oil and personal care photography by Lindsey Dalton"),
    ("now-pets", "NOW Pets", "Pet health and wellness.",
     "NOW Pets pet-wellness product photography by Lindsey Dalton"),
    ("now-sports", "NOW Sports", "Sports nutrition and recovery.",
     "NOW Sports nutrition and recovery photography by Lindsey Dalton"),
]

# Specific alt text for shots we want described precisely.
ALT = {
    "now-foods-01": "Hands holding an open pouch of NOW Real Food organic raw walnuts",
    "now-foods-11": "NOW BetterStevia organic sweetener on a white pedestal against a purple backdrop",
    "now-supplements-03": "A bottle of NOW Calcium D-Glucarate with a single capsule on a wood table",
    "now-solutions-09": "NOW Wintergreen essential oil beside a ceramic diffuser and a houseplant",
    "now-pets-05": "A calico cat resting beside a bottle of NOW Pets Omega-3 Mini Gels in warm light",
    "now-sports-04": "NOW Sports R&R Rest & Repair recovery capsules lit by the glow of a salt lamp",
}

HERO = "now-foods-01"  # portrait hero in the split header


def thumbs(slug):
    d = os.path.join(IMG, slug)
    return sorted(f for f in os.listdir(d) if f.endswith("-thumb.webp"))


def dims(path):
    with Image.open(path) as im:
        return im.size


def gallery_items(slug, alt_base):
    out = []
    for t in thumbs(slug):
        key = t.replace("-thumb.webp", "")
        full = f"assets/img/{slug}/{key}-full.webp"
        thumb = f"assets/img/{slug}/{t}"
        w, h = dims(os.path.join(IMG, slug, t))
        alt = ALT.get(key, alt_base)
        out.append((thumb, full, w, h, alt))
    return out


# ---------------------------------------------------------------- brand assets
def _font(size):
    for p in (
        "/System/Library/Fonts/HelveticaNeue.ttc",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/Library/Fonts/Arial.ttf",
    ):
        try:
            return ImageFont.truetype(p, size)
        except Exception:  # noqa: BLE001
            continue
    return ImageFont.load_default()


def make_icon(px, out):
    im = Image.new("RGB", (px, px), INK)
    d = ImageDraw.Draw(im)
    f = _font(int(px * 0.5))
    d.text((px / 2, px / 2), "dd", font=f, fill=PAPER, anchor="mm")
    im.save(out)


def make_og(out):
    src = os.path.join(IMG, "now-pets", "now-pets-05-full.webp")
    tw, th = 1200, 630
    with Image.open(src) as im:
        im = im.convert("RGB")
        w, h = im.size
        scale = max(tw / w, th / h)
        im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
        left = (im.width - tw) // 2
        top = (im.height - th) // 2
        im.crop((left, top, left + tw, top + th)).save(out, "JPEG", quality=86)


def build_assets():
    try:
        make_icon(32, os.path.join(ROOT, "assets", "favicon-32.png"))
        make_icon(180, os.path.join(ROOT, "assets", "apple-touch-icon.png"))
        make_og(os.path.join(ROOT, "assets", "og.jpg"))
        print("  brand assets: favicon-32.png, apple-touch-icon.png, og.jpg")
    except Exception as e:  # noqa: BLE001
        print(f"  WARN brand assets skipped: {e}")


# ----------------------------------------------------------------------- styles
CSS = """
*,*::before,*::after{box-sizing:border-box}
:root{
  --ink:#16130f; --paper:#faf8f5; --muted:#6f675e; --line:#e7e1d8;
  --accent:#9a6a43; --maxw:1240px;
  --sans:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;
  --serif:Georgia,"Times New Roman",serif;
}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased;
  font-feature-settings:"kern";}
img{display:block;max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 28px}
.kicker{font-size:12px;letter-spacing:.22em;text-transform:uppercase;
  color:var(--muted);margin:0 0 18px}
h1,h2,h3{font-weight:500;letter-spacing:-.02em;line-height:1.08;margin:0}
em{font-family:var(--serif);font-style:italic;font-weight:400}

/* header */
.head{position:sticky;top:0;z-index:50;background:rgba(250,248,245,.82);
  backdrop-filter:saturate(180%) blur(12px);
  border-bottom:1px solid transparent;transition:border-color .3s}
.head.scrolled{border-color:var(--line)}
.head .wrap{display:flex;align-items:center;justify-content:space-between;height:72px}
.brand{font-size:13px;letter-spacing:.2em;text-transform:uppercase;font-weight:600}
.nav{display:flex;gap:34px}
.nav a{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);
  transition:color .2s}
.nav a:hover{color:var(--ink)}
.menu-btn{display:none;border:0;background:none;font:inherit;cursor:pointer;
  font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink)}

/* hero */
.hero{padding:64px 0 92px}
.hero .wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:64px;align-items:center}
.hero h1{font-size:clamp(38px,6vw,76px)}
.hero .lede{font-size:19px;color:var(--muted);max-width:30em;margin:26px 0 36px}
.actions{display:flex;gap:14px;flex-wrap:wrap}
.btn{display:inline-block;padding:14px 26px;background:var(--ink);color:var(--paper);
  font-size:13px;letter-spacing:.1em;text-transform:uppercase;border-radius:2px;
  transition:opacity .2s}
.btn:hover{opacity:.82}
.btn-ghost{display:inline-block;padding:14px 26px;border:1px solid var(--line);
  font-size:13px;letter-spacing:.1em;text-transform:uppercase;border-radius:2px;
  transition:border-color .2s}
.btn-ghost:hover{border-color:var(--ink)}
.hero-media{margin:0;overflow:hidden;border-radius:3px}
.hero-media img{width:100%;aspect-ratio:4/5;object-fit:cover}

/* section scaffolding */
.section{padding:84px 0;border-top:1px solid var(--line)}
.section-head{max-width:var(--maxw);margin:0 auto 14px;padding:0 28px}
.section-head h2{font-size:clamp(26px,3.4vw,40px)}
.section-head p{color:var(--muted);margin:14px 0 0;max-width:46em}

/* work / galleries */
.gallery{margin-top:64px}
.gallery:first-of-type{margin-top:48px}
.gallery-head{display:flex;align-items:baseline;justify-content:space-between;
  gap:20px;border-bottom:1px solid var(--line);padding-bottom:16px;margin-bottom:26px}
.gallery-head h3{font-size:23px}
.gallery-head .blurb{color:var(--muted);font-size:15px;text-align:right}
.grid{columns:4;column-gap:18px}
.tile{break-inside:avoid;margin:0 0 18px;cursor:zoom-in;position:relative;
  border-radius:3px;overflow:hidden;background:#efeae2}
.tile img{width:100%;transition:transform .6s cubic-bezier(.2,.8,.2,1),opacity .6s}
.tile:hover img{transform:scale(1.04)}

/* clients */
.clients{text-align:center}
.clients .chips{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;
  margin-top:36px}
.chip{border:1px solid var(--line);border-radius:999px;padding:11px 22px;
  font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}

/* services */
.svc{display:grid;grid-template-columns:repeat(3,1fr);gap:30px;margin-top:56px}
.svc article{border-top:2px solid var(--ink);padding-top:22px}
.svc h3{font-size:20px;margin-bottom:10px}
.svc p{color:var(--muted);font-size:15.5px;margin:0}

/* about */
.about .wrap{display:grid;grid-template-columns:1fr 1.2fr;gap:64px;align-items:center}
.about-media{margin:0;border-radius:3px;overflow:hidden}
.about-media img{width:100%;aspect-ratio:4/5;object-fit:cover}
.about-body p{font-size:18px;margin:0 0 18px}
.about-body p:last-child{margin-bottom:0}

/* contact */
.contact{text-align:center;padding:104px 0}
.contact h2{font-size:clamp(30px,5vw,58px);max-width:14ch;margin:0 auto}
.contact p{color:var(--muted);margin:22px auto 36px;max-width:38em}
.mail{font-family:var(--serif);font-style:italic;font-size:21px;
  border-bottom:1px solid var(--line);padding-bottom:3px}
.mail:hover{border-color:var(--ink)}

/* footer */
.foot{border-top:1px solid var(--line);padding:46px 0}
.foot .wrap{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;
  align-items:center;color:var(--muted);font-size:13px;letter-spacing:.04em}

/* reveal */
[data-reveal]{opacity:0;transform:translateY(22px);
  transition:opacity .8s ease,transform .8s ease}
[data-reveal].in{opacity:1;transform:none}

/* lightbox */
.lb{position:fixed;inset:0;z-index:100;background:rgba(20,17,13,.94);
  display:none;align-items:center;justify-content:center;padding:5vmin}
.lb.open{display:flex}
.lb img{max-width:92vw;max-height:86vh;width:auto;height:auto;border-radius:2px}
.lb figcaption{position:absolute;bottom:22px;left:0;right:0;text-align:center;
  color:rgba(250,248,245,.7);font-size:13px;letter-spacing:.04em;padding:0 20px}
.lb button{position:absolute;background:none;border:0;color:var(--paper);
  cursor:pointer;font-size:30px;line-height:1;opacity:.7;transition:opacity .2s;
  padding:14px}
.lb button:hover{opacity:1}
.lb .lb-close{top:14px;right:18px;font-size:34px}
.lb .lb-prev{left:10px;top:50%;transform:translateY(-50%)}
.lb .lb-next{right:10px;top:50%;transform:translateY(-50%)}

@media(max-width:1000px){.grid{columns:3}}
@media(max-width:860px){
  .nav{position:fixed;inset:72px 0 auto;flex-direction:column;gap:0;
    background:var(--paper);border-bottom:1px solid var(--line);
    transform:translateY(-120%);transition:transform .3s;padding:8px 0}
  .nav.open{transform:none}
  .nav a{padding:16px 28px;font-size:14px}
  .menu-btn{display:block}
  .hero .wrap,.about .wrap{grid-template-columns:1fr;gap:40px}
  .hero-media{order:-1}
  .svc{grid-template-columns:1fr;gap:28px}
}
@media(max-width:620px){.grid{columns:2;column-gap:12px}.tile{margin-bottom:12px}}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  [data-reveal]{opacity:1;transform:none;transition:none}
  .tile img{transition:none}
}
"""

JS = """
// header border on scroll
var head=document.querySelector('.head');
addEventListener('scroll',function(){head.classList.toggle('scrolled',scrollY>10)});
// mobile menu
var mb=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
mb.addEventListener('click',function(){nav.classList.toggle('open')});
nav.addEventListener('click',function(e){if(e.target.tagName==='A')nav.classList.remove('open')});
// reveal on scroll
var io=new IntersectionObserver(function(es){es.forEach(function(en){
  if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},
  {rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('[data-reveal]').forEach(function(el){io.observe(el)});
// lightbox
var tiles=[].slice.call(document.querySelectorAll('.tile'));
var lb=document.getElementById('lb'),lbImg=lb.querySelector('img'),
    lbCap=lb.querySelector('figcaption'),idx=0;
function show(i){idx=(i+tiles.length)%tiles.length;var t=tiles[idx];
  lbImg.src=t.dataset.full;lbImg.alt=t.dataset.alt;lbCap.textContent=t.dataset.alt;}
function open(i){show(i);lb.classList.add('open');document.body.style.overflow='hidden';}
function close(){lb.classList.remove('open');lbImg.src='';document.body.style.overflow='';}
tiles.forEach(function(t,i){t.addEventListener('click',function(){open(i)});
  t.setAttribute('tabindex','0');t.setAttribute('role','button');
  t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(i)}});});
lb.querySelector('.lb-close').addEventListener('click',close);
lb.querySelector('.lb-prev').addEventListener('click',function(e){e.stopPropagation();show(idx-1)});
lb.querySelector('.lb-next').addEventListener('click',function(e){e.stopPropagation();show(idx+1)});
lb.addEventListener('click',function(e){if(e.target===lb)close()});
addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;
  if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1)});
// footer year
document.getElementById('yr').textContent=new Date().getFullYear();
"""


def esc(s):
    return html.escape(s, quote=True)


def build_html():
    hero_slug = "now-foods"
    hw, hh = dims(os.path.join(IMG, hero_slug, f"{HERO}-thumb.webp"))

    # galleries
    gal_html = []
    for slug, title, blurb, alt_base in GALLERIES:
        tiles = []
        for thumb, full, w, h, alt in gallery_items(slug, alt_base):
            tiles.append(
                f'<figure class="tile" data-full="{full}" data-alt="{esc(alt)}">'
                f'<img src="{thumb}" width="{w}" height="{h}" loading="lazy" '
                f'decoding="async" alt="{esc(alt)}"></figure>'
            )
        gal_html.append(
            f'<div class="gallery" id="{slug}" data-reveal>'
            f'<div class="gallery-head"><h3>{esc(title)}</h3>'
            f'<span class="blurb">{esc(blurb)}</span></div>'
            f'<div class="grid">{"".join(tiles)}</div></div>'
        )

    desc = ("Lindsey Dalton is a commercial product photographer and graphic "
            "designer creating clean, appetizing imagery for health, wellness, "
            "and food brands.")
    og_img = f"{SITE_URL}/assets/og.jpg"

    ld = (
        '{"@context":"https://schema.org","@graph":['
        '{"@type":"ProfessionalService","@id":"%s/#business",'
        '"name":"Dalton Design & Photo","url":"%s/","email":"%s",'
        '"image":"%s","description":%s,'
        '"serviceType":"Commercial and product photography",'
        '"areaServed":"US","priceRange":"$$",'
        '"founder":{"@id":"%s/#lindsey"},'
        '"knowsAbout":["Product photography","Commercial photography",'
        '"Food photography","Graphic design","Art direction"]},'
        '{"@type":"Person","@id":"%s/#lindsey","name":"Lindsey Dalton",'
        '"jobTitle":"Commercial Photographer & Graphic Designer",'
        '"worksFor":{"@id":"%s/#business"},"email":"%s"},'
        '{"@type":"WebSite","url":"%s/","name":"Dalton Design & Photo",'
        '"publisher":{"@id":"%s/#business"}}]}'
    ) % (SITE_URL, SITE_URL, EMAIL, og_img, '"%s"' % desc, SITE_URL,
         SITE_URL, SITE_URL, EMAIL, SITE_URL, SITE_URL)

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dalton Design &amp; Photo — Commercial &amp; Product Photography by Lindsey Dalton</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE_URL}/">
<meta name="theme-color" content="{INK}">
<meta property="og:type" content="website">
<meta property="og:title" content="Dalton Design &amp; Photo — Commercial &amp; Product Photography">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" as="image" href="assets/img/{hero_slug}/{HERO}-full.webp" fetchpriority="high">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<header class="head">
  <div class="wrap">
    <a href="#top" class="brand">Dalton Design &amp; Photo</a>
    <button class="menu-btn" aria-label="Menu" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Primary">
      <a href="#work">Work</a><a href="#clients">Clients</a>
      <a href="#services">Services</a><a href="#about">About</a><a href="#contact">Contact</a>
    </nav>
  </div>
</header>

<main id="top">
  <section class="hero">
    <div class="wrap">
      <div class="hero-copy" data-reveal>
        <p class="kicker">Commercial &amp; Product Photography</p>
        <h1>Product photography with a <em>designer&rsquo;s eye</em>.</h1>
        <p class="lede">Lindsey Dalton makes products look irresistible &mdash; clean,
          appetizing imagery for health, wellness, and food brands, built for packaging,
          e-commerce, ads, and social.</p>
        <div class="actions">
          <a class="btn" href="#work">View work</a>
          <a class="btn-ghost" href="#contact">Request a quote</a>
        </div>
      </div>
      <figure class="hero-media" data-reveal>
        <img src="assets/img/{hero_slug}/{HERO}-full.webp" width="{hw}" height="{hh}"
          fetchpriority="high" decoding="async"
          alt="{esc(ALT[HERO])}">
      </figure>
    </div>
  </section>

  <section class="section" id="work">
    <div class="section-head" data-reveal>
      <p class="kicker">Selected Work</p>
      <h2>Sixty shots across six product lines.</h2>
      <p>A cohesive library shot and styled for NOW Health Group &mdash; from pantry
        staples and sports nutrition to essential oils and pet care.</p>
    </div>
    {"".join(gal_html)}
  </section>

  <section class="section clients" id="clients" data-reveal>
    <div class="wrap">
      <p class="kicker">Trusted By</p>
      <h2>NOW Health Group</h2>
      <div class="chips">
        <span class="chip">NOW Foods</span>
        <span class="chip">NOW Sports</span>
        <span class="chip">NOW Solutions</span>
        <span class="chip">NOW Pets</span>
        <span class="chip">Protocol for Life Balance</span>
      </div>
    </div>
  </section>

  <section class="section" id="services">
    <div class="section-head" data-reveal>
      <p class="kicker">Services</p>
      <h2>Shot, styled, and designed to sell.</h2>
    </div>
    <div class="wrap">
      <div class="svc" data-reveal>
        <article><h3>Product &amp; Studio</h3>
          <p>Clean catalog and e-commerce imagery on seamless backdrops &mdash;
            consistent, on-brand, and retail-ready.</p></article>
        <article><h3>Lifestyle &amp; Styling</h3>
          <p>Products in context with natural light and styled sets that make
            them feel at home in a customer&rsquo;s life.</p></article>
        <article><h3>Creative &amp; Design</h3>
          <p>A decade of graphic design behind the lens &mdash; art direction and
            assets composed for packaging, web, ads, and social.</p></article>
      </div>
    </div>
  </section>

  <section class="section about" id="about">
    <div class="wrap">
      <figure class="about-media" data-reveal>
        <img src="assets/img/now-pets/now-pets-05-full.webp" width="600" height="400"
          loading="lazy" decoding="async"
          alt="{esc(ALT['now-pets-05'])}">
      </figure>
      <div class="about-body" data-reveal>
        <p class="kicker">About</p>
        <p>Lindsey Dalton is a commercial photographer and graphic designer with over
          a decade of experience making products look their best.</p>
        <p>Through Dalton Design &amp; Photo, she shoots and styles clean, appetizing
          product imagery for health, wellness, and food brands &mdash; supplements,
          sports nutrition, everyday foods, and pet care. A design background means
          every frame is composed with its destination in mind: packaging, online
          storefronts, paid ads, and social.</p>
        <p>The result is a cohesive, ready-to-use image library brands can put
          straight to work.</p>
      </div>
    </div>
  </section>

  <section class="contact" id="contact" data-reveal>
    <div class="wrap">
      <p class="kicker">Get in touch</p>
      <h2>Let&rsquo;s make your product look its best.</h2>
      <p>Tell me about your brand, your products, and where the images need to live.
        I&rsquo;ll send back a quote and a plan.</p>
      <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap">
    <span>Dalton Design &amp; Photo</span>
    <span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
    <span>&copy; <span id="yr">{YEAR}</span> Lindsey Dalton</span>
  </div>
</footer>

<div class="lb" id="lb" aria-hidden="true">
  <button class="lb-close" aria-label="Close">&times;</button>
  <button class="lb-prev" aria-label="Previous">&#8249;</button>
  <button class="lb-next" aria-label="Next">&#8250;</button>
  <img alt="">
  <figcaption></figcaption>
</div>

<script>{JS}</script>
</body>
</html>
"""
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(page)
    n = sum(len(thumbs(s)) for s, *_ in GALLERIES)
    print(f"  index.html written ({n} gallery images, {len(page)//1024} KB)")


if __name__ == "__main__":
    build_assets()
    build_html()
    print("Done.")
