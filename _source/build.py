#!/usr/bin/env python3
"""Generates the static Sleek Home Design & Renovation website."""
import os, html, json, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landing import LANDING
from blog import POSTS

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIZ = 'Sleek Home Design & Renovation'
ADDR1, ADDR2 = '597 Jackson Ave', 'Winnipeg, MB R3M 2J2, Canada'
POSTAL = 'R3M 2J2'
PHONES = [('+1 (431) 588-6789', '+14315886789'), ('+1 (431) 388-9220', '+14313889220'), ('+1 (204) 698-6006', '+12046986006')]
EMAIL = 'sleekhomereno@gmail.com'
MAP_Q = '597+Jackson+Ave,+Winnipeg,+MB+R3M+2J2,+Canada'
# Opening hours (confirmed by the owner). Rows: (label, days for schema, opens, closes) - None = closed.
HOURS = [('Monday to Friday', ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], '10:00', '18:00'),
         ('Saturday', ['Saturday'], '11:00', '18:00'),
         ('Sunday', ['Sunday'], None, None)]
def _t(h): H, M = map(int, h.split(':')); return f"{H % 12 or 12}{':%02d' % M if M else ''} {'a.m.' if H < 12 else 'p.m.'}"
def hours_rows(): return [(l, f'{_t(o)}&ndash;{_t(c)}' if o else 'Closed') for l, _, o, c in HOURS]
def hours_html(cls='hours'):
    return f'<dl class="{cls}">' + ''.join(f'<dt>{l}</dt><dd>{v}</dd>' for l, v in hours_rows()) + '</dl>'
def hours_text(): return '; '.join(f'{l} {v}' for l, v in hours_rows()).replace('&ndash;', '-')
SOCIAL = [
 ('Facebook', 'https://www.facebook.com/profile.php?id=61596311229442',
  '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M9.1 23.7v-8H6.6V12h2.5v-1.6c0-4.1 1.8-6 5.9-6 .8 0 2.1.2 2.6.3v3.3h-1.4c-1.6 0-2.3.6-2.3 2.2V12h3.6l-.6 3.7h-3V24C19.4 23.2 24 18.2 24 12 24 5.4 18.6 0 12 0S0 5.4 0 12c0 5.6 3.9 10.4 9.1 11.7Z"/></svg>'),
 ('Instagram', 'https://www.instagram.com/sleek_homedesign/',
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5"/><circle cx="12" cy="12" r="4.3"/><circle cx="17.6" cy="6.4" r="1.2" fill="currentColor" stroke="none"/></svg>'),
 ('TikTok', 'https://www.tiktok.com/@sleek_homedesign',
  '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.5 0h3.9c.1 1.5.6 3.1 1.8 4.2 1.1 1.1 2.7 1.6 4.2 1.8V10c-1.4 0-2.9-.3-4.2-1-.6-.3-1.1-.6-1.6-.9v8.7c-.1 1.4-.5 2.8-1.4 3.9-1.3 1.9-3.6 3.2-5.9 3.2-1.4.1-2.9-.3-4.1-1-2-1.2-3.4-3.4-3.7-5.7v-1.5c.2-1.9 1.1-3.7 2.6-5 1.7-1.4 4-2.1 6.2-1.7v4.4c-1-.3-2.2-.2-3 .4-.6.4-1.1 1-1.4 1.8-.2.5-.1 1.1-.1 1.6.2 1.6 1.8 3 3.5 2.9 1.1 0 2.2-.7 2.8-1.6.2-.3.4-.7.4-1.1.1-1.8.1-3.6.1-5.4V0Z"/></svg>'),
]
def social_links(cls='social'):
    return f'<div class="{cls}">' + ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n} (opens in a new tab)">{ic}</a>' for n, u, ic in SOCIAL) + '</div>'
e = html.escape

ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
PHONE_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h3l2 5-2.5 1.5a11 11 0 0 0 6 6L15 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
KNOB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9 6l-6 6 6 6M15 6l6 6-6 6"/></svg>'
ICONS = {
 'truck': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></svg>',
 'tools': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8M3 21l6-6M4 4l5 5M3 7l4-4 3 3-4 4z"/></svg>',
 'gem': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M6 3h12l4 6-10 12L2 9zM2 9h20M9 3l3 18M15 3l-3 18"/></svg>',
 'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg>',
}

# ------------------------------------------------------------------ projects
P = [
 # slug, title, type, category, image-stem, has_before, summary, scope list, products
 ('black-marble-media-wall', 'Black Marble Media Wall', 'Living room renovation', 'living', 'living-black-marble-wall', True,
  'A plain, patched living-room wall turned into the focal point of the home: a full-height black-and-gold marble feature wall framed by charcoal fluted panels, with a floating media console and warm LED cove lighting.',
  ['Wall preparation and levelling', 'UV marble sheet feature wall', 'Charcoal fluted wall panels', 'Floating media console', 'LED cove and under-console lighting'],
  'UV marble sheets, fluted wall panels, LED lighting'),
 ('oak-and-glass-staircase', 'Oak and Glass Staircase', 'Staircase renovation', 'stairs', 'staircase-glass', True,
  'Worn carpeted stairs rebuilt into a light, modern staircase: oak-look treads, a marble-look wall, vertical wood slats and a frameless glass balustrade with LED step lights.',
  ['Stair tread and riser cladding', 'Marble-look wall finish', 'Vertical wood slat screen', 'Frameless glass balustrade', 'Integrated LED step lighting'],
  'Stair cladding, UV marble sheets, wood slat panels, lighting'),
 ('grey-marble-bathroom', 'Grey Marble Bathroom', 'Bathroom renovation', 'kitchbath', 'bathroom-marble-shower', True,
  'A dated tub-and-shower bathroom reimagined with grey marble walls, a glass walk-in shower with recessed niche, a backlit mirror and a modern vanity.',
  ['Tub removal and walk-in shower', 'Grey marble wall finish', 'Glass shower enclosure', 'Backlit LED mirror', 'Vanity and plumbing fixtures'],
  'UV marble sheets, plumbing fixtures, lighting'),
 ('grey-marble-reception', 'Grey Marble Reception', 'Commercial interior', 'commercial', 'reception-grey-marble', True,
  'An empty office front transformed into a welcoming reception: a grey marble feature wall and desk front, oak slat accents and illuminated platform steps.',
  ['Marble-look reception desk front', 'Grey marble feature wall', 'Oak slat accent panels', 'LED platform lighting', 'LVP flooring'],
  'UV marble sheets, wood slat panels, LVP flooring, lighting'),
 ('charcoal-fluted-living-room', 'Charcoal Fluted Living Room', 'Living room renovation', 'living', 'living-dark-fluted', True,
  'A bare wall and worn floor upgraded into a dramatic lounge: a white marble media wall between charcoal fluted panels, warm backlighting and new flooring.',
  ['White marble media wall', 'Charcoal fluted side panels', 'Recessed backlighting', 'New flooring throughout'],
  'UV marble sheets, fluted wall panels, flooring, lighting'),
 ('office-front-desk', 'Office Front Desk', 'Commercial interior', 'commercial', 'office-front-desk', True,
  'A plain front office made over with a white marble reception counter, a grey marble feature wall framed in black fluted panels and glass-fronted meeting rooms.',
  ['Marble reception counter', 'Grey marble feature wall', 'Black fluted wall panels', 'LED counter lighting'],
  'UV marble sheets, fluted wall panels, lighting'),
 ('fireplace-feature-wall', 'Fireplace Feature Wall', 'Living room renovation', 'living', 'fireplace-feature-wall', True,
  'A plain TV wall rebuilt around a linear electric fireplace, with a white marble surround, oak fluted panels and wall sconces for a warm, layered look.',
  ['Built-out feature wall', 'Linear electric fireplace', 'White marble surround', 'Oak fluted panels', 'Wall sconces'],
  'UV marble sheets, fluted wall panels, electrical, lighting'),
 ('marble-staircase-wall', 'Marble Staircase Wall', 'Staircase renovation', 'stairs', 'staircase-marble', True,
  'Carpeted stairs and a scuffed stairwell refreshed with white treads, a grey marble wall, oak slats and LED step lighting.',
  ['Stair tread replacement', 'Grey marble stairwell wall', 'Oak slat accent', 'LED step lighting'],
  'UV marble sheets, stair cladding, lighting'),
 ('fluted-staircase', 'Fluted Staircase', 'Staircase renovation', 'stairs', 'staircase-fluted', True,
  'A carpeted staircase opened up with a dark fluted divider wall, marble-look panels and lit treads for a striking entry.',
  ['Fluted divider wall', 'Marble-look wall panels', 'Stair cladding', 'LED step lighting'],
  'Fluted wall panels, UV marble sheets, lighting'),
 ('wood-panel-media-wall', 'Wood-Panel Media Wall', 'Living room renovation', 'living', 'living-wood-panel-wall', True,
  'An empty living-room wall turned into a warm media feature with oak fluted panels, a white marble centre and a floating, backlit console.',
  ['Oak fluted wall panels', 'White marble centre panel', 'Floating backlit console'],
  'Fluted wall panels, UV marble sheets, lighting'),
 ('office-corridor', 'Office Corridor', 'Commercial interior', 'commercial', 'office-hallway', True,
  'A cluttered office corridor finished with white marble walls, dark fluted accents, warm wood-look flooring and concealed LED lighting.',
  ['Marble wall finish', 'Fluted accent panels', 'Wood-look flooring', 'Concealed LED lighting'],
  'UV marble sheets, fluted panels, LVP flooring, lighting'),
 ('office-reception-lounge', 'Office Reception and Lounge', 'Commercial interior', 'commercial', 'office-reception', True,
  'A mid-construction office space completed as a calm reception and lounge, with a marble desk, fluted panels and new flooring.',
  ['Reception desk', 'Marble and fluted wall finishes', 'New flooring', 'Lighting'],
  'UV marble sheets, fluted panels, LVP flooring'),
 ('open-plan-lvp-flooring', 'Open-Plan LVP Flooring', 'Flooring', 'stairs', 'basement-spc-flooring', True,
  'A bare, stained concrete floor finished with waterproof grey-oak LVP flooring across an open-plan living and kitchen area.',
  ['Subfloor preparation', 'LVP luxury vinyl plank flooring', 'Trims and transitions'],
  'LVP flooring'),
 ('marble-backsplash-kitchen', 'Marble Backsplash Kitchen', 'Kitchen renovation', 'kitchbath', 'kitchen-backsplash', True,
  'Oak cabinets and a tiled backsplash replaced with high-gloss grey cabinetry, a grey marble backsplash, fluted accent panels and under-cabinet lighting.',
  ['Kitchen cabinets', 'UV marble sheet backsplash', 'Fluted accent panels', 'Under-cabinet LED lighting'],
  'Kitchen cabinets, UV marble sheets, fluted panels, lighting'),
 ('walk-in-shower-upgrade', 'Walk-in Shower Upgrade', 'Bathroom renovation', 'kitchbath', 'bathroom-shower', True,
  'A dated acrylic shower replaced with white marble walls, a black-framed glass enclosure, a lit niche and a wood-look fluted accent.',
  ['White marble shower walls', 'Black-framed glass enclosure', 'Lit shower niche', 'Fluted accent wall', 'Rain shower fixtures'],
  'UV marble sheets, fluted panels, plumbing fixtures'),
 ('powder-room-vanity', 'Powder Room Vanity', 'Bathroom renovation', 'kitchbath', 'bathroom-vanity', True,
  'A basic powder room refreshed with a grey wood-look fluted wall, white marble panels, a round backlit mirror and a modern vanity with brushed-gold fixtures.',
  ['Grey wood-look fluted wall', 'White marble wall panels', 'Round backlit mirror', 'Vanity and fixtures'],
  'Fluted panels, UV marble sheets, plumbing fixtures, lighting'),
 ('executive-boardroom', 'Executive Boardroom', 'Commercial design', 'commercial', 'boardroom-grey-marble', False,
  'A boardroom designed around a grey marble feature wall, black fluted panels, ring pendant lighting and warm wood-look flooring.',
  ['Grey marble feature wall', 'Black fluted panels', 'Pendant and cove lighting', 'Wood-look flooring'],
  'UV marble sheets, fluted panels, lighting, flooring'),
 ('marble-reception-desk', 'Marble Reception Desk', 'Commercial design', 'commercial', 'reception-marble-desk', False,
  'A bright reception with a bold white-and-grey marble desk and feature wall, fluted panels and a ring chandelier.',
  ['Marble desk and feature wall', 'Fluted wall panels', 'Statement lighting'],
  'UV marble sheets, fluted panels, lighting'),
 ('dark-marble-living-room', 'Dark Marble Living Room', 'Living room design', 'living', 'living-dark-marble', False,
  'A moody lounge with a dark marble media wall, black fluted panels and a floating, backlit console.',
  ['Dark marble media wall', 'Black fluted panels', 'Backlit floating console'],
  'UV marble sheets, fluted panels, lighting'),
]
CATS = [('all', 'All'), ('living', 'Living rooms'), ('kitchbath', 'Kitchens and bathrooms'), ('stairs', 'Staircases and flooring'), ('commercial', 'Commercial')]
EXTRA = {  # additional gallery images per project
 'executive-boardroom': ['boardroom-dark-fluted'],
 'dark-marble-living-room': ['dark-marble-media-wall'],
 'marble-reception-desk': [],
 'black-marble-media-wall': ['marble-tv-wall'],
 'open-plan-lvp-flooring': ['oak-flooring-lounge', 'staircase-grey-floor'],
}

def hero_img(p):
    return f"{p[4]}-after" if p[5] else p[4]

# ------------------------------------------------------------------ layout
NAV = [('work.html', 'Work'), ('services.html', 'Services'), ('products.html', 'Products'), ('about.html', 'About'), ('contact.html', 'Contact')]

SITE = 'https://www.sleekhomereno.ca/'
BIZ_ID = SITE + '#business'
PAGES = []  # every generated page, for sitemap.xml and llms.txt

def ld_tags(objs):
    return ''.join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs if o)

def crumbs_ld(items):
    """items: [(name, path)], path relative to the site root ('' = home)."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + u} for i, (n, u) in enumerate([('Home', '')] + items, 1)]}

def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}

def business_ld(full=True):
    ld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": BIZ_ID, "name": BIZ,
          "url": SITE, "telephone": PHONES[0][1], "email": EMAIL,
          "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Winnipeg", "addressRegion": "MB", "postalCode": POSTAL, "addressCountry": "CA"},
          "image": SITE + "assets/img/living-room-marble-oak.jpg", "logo": SITE + "assets/img/logo-ink.png",
          "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c} for _, d, o, c in HOURS if o]}
    if full:
        ld.update({"description": "Home renovation, design and premium construction materials in Winnipeg, Manitoba: feature walls, kitchens, bathrooms, staircases, flooring and commercial interiors; UV marble sheets, fluted wall panels and LVP flooring.",
          "contactPoint": [{"@type": "ContactPoint", "telephone": t, "contactType": "customer service", "areaServed": "CA"} for _, t in PHONES],
          "areaServed": {"@type": "City", "name": "Winnipeg", "containedInPlace": {"@type": "AdministrativeArea", "name": "Manitoba"}},
          "slogan": "Modern Living. Beautiful Spaces.", "sameAs": [u for _, u, _ in SOCIAL] + [GOOGLE["url"]],
          "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAP_Q,
          "knowsAbout": ["Home renovation", "Kitchen renovation", "Bathroom renovation", "Feature walls", "Staircase renovation", "Commercial renovation", "UV marble sheets", "Fluted wall panels", "LVP flooring", "Kitchen cabinets"],
          "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Renovation services and products", "itemListElement": [
              {"@type": "Offer", "itemOffered": {"@type": "Service", "name": L['h1'][0].upper() + L['h1'][1:], "url": SITE + L['slug'] + '.html'}} for L in LANDING]}})
    return ld

def head(title, desc, r, extra='', fname='index.html'):
    url = SITE + ('' if fname == 'index.html' else fname)
    return f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0B0B0C">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_CA">
<meta property="og:site_name" content="{BIZ}">
<meta name="geo.region" content="CA-MB">
<meta name="geo.placename" content="Winnipeg">
<meta property="og:image" content="{SITE}assets/img/living-room-marble-oak.jpg">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<link rel="icon" href="{r}assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/img/favicon.png">
<link rel="preload" href="{r}assets/fonts/sora.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/style.css">
{extra}</head>
'''

def header(active, r):
    links = ''.join(f'<a href="{r}{h}"' + (' aria-current="page"' if h == active else '') + f'>{t}</a>' for h, t in NAV if h != 'contact.html')
    mlinks = ''.join(f'<a href="{r}{h}">{t}</a>' for h, t in NAV)
    phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r}index.html" aria-label="{BIZ} home">
      <img class="logo-dark" src="{r}assets/img/logo-mark-ink.webp" alt="" width="360" height="152">
      <img class="logo-light" src="{r}assets/img/logo-mark-white.webp" alt="" width="360" height="152">
      <span class="wordmark" aria-hidden="true"><b>HOME DESIGN</b><span>&amp; RENOVATION</span></span>
    </a>
    <nav class="nav" aria-label="Primary">
      {links}
      <a class="btn" href="{r}contact.html"{' aria-current="page"' if active == 'contact.html' else ''}>Contact Us</a>
    </nav>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav"><i></i><i></i><i></i></button>
  </div>
</header>
<nav class="mobile-nav" id="mobile-nav" aria-label="Mobile">
  <a href="{r}index.html">Home</a>{mlinks}
  <div class="meta">
    <p>{ADDR1}, {ADDR2}<br>{phones}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    {hours_html()}
    {social_links()}
  </div>
</nav>
'''

def footer(r):
    phones = ''.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    explore = ''.join(f'<a href="{r}{h}">{t}</a>' for h, t in NAV)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="top">
      <div class="mark"><img src="{r}assets/img/logo-white.webp" alt="{BIZ}" width="660" height="356" loading="lazy" decoding="async"><p>Modern home design, renovation solutions and premium construction materials.</p>{social_links()}</div>
      <div class="col wide"><b>{BIZ}</b><p>{ADDR1}<br>{ADDR2}</p><b class="hours-h">Hours</b>{hours_html()}<a class="gold-link" href="https://www.google.com/maps/search/?api=1&amp;query={MAP_Q}" target="_blank" rel="noopener" style="margin-top:12px">Get directions</a></div>
      <div class="col wide"><b>Contact</b>{phones}<a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="col"><b>Explore</b>{explore}</div>
    </div>
    <div class="foot-word" aria-hidden="true"><span class="fit" style="--n:10">SLEEK HOME</span></div>
    <div class="bottom"><span>&copy; <span data-year>2026</span> {BIZ}. All rights reserved.</span><span>Winnipeg, Manitoba</span></div>
  </div>
</footer>
<a class="call-fab" href="tel:{PHONES[0][1]}" aria-label="Call {PHONES[0][0]}">{PHONE_I}</a>
<script src="{r}js/main.js"></script>
</body>
</html>
'''

def page(fname, title, desc, active, body, r='', main_cls='main', extra_head='', ld=()):
    if len(title) > 70 and title.endswith(' | Sleek Home'): title = title[:-len(' | Sleek Home')]  # keep titles inside Google's display width
    if fname != '404.html': PAGES.append((fname, title, desc))
    out = head(title, desc, r, extra_head + ld_tags(ld), fname) + '<body>\n' + header(active, r) + f'<main class="{main_cls}" id="main">\n' + body + '\n</main>\n' + footer(r)
    path = os.path.join(OUT, fname)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(out)

from PIL import Image as _PI
_DIM = {}
def dims(src):
    if src not in _DIM:
        with _PI.open(os.path.join(OUT, 'assets/img', src + '.webp')) as im: _DIM[src] = im.size
    return _DIM[src]

def srcset_of(src, r):
    W, H = dims(src)
    out = []
    for d, w in (('m/', 800), ('l/', 1200)):
        if W > w + 20 and os.path.exists(os.path.join(OUT, 'assets/img', d + src + '.webp')): out.append(f'{r}assets/img/{d}{src}.webp {w}w')
    return ', '.join(out + [f'{r}assets/img/{src}.webp {W}w'])

def img(src, alt, r, cls='fx reveal', w=None, h=None, lazy=True, sizes='(max-width: 900px) 100vw, 50vw'):
    W, H = dims(src)
    srcset = srcset_of(src, r) if W > 820 else ''
    ss = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ''
    return f'<img class="{cls}" src="{r}assets/img/{src}.webp"{ss} alt="{e(alt)}" width="{W}" height="{H}"' + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '>'

def contact_lines(r=''):
    phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    return f'{phones}<br><a href="mailto:{EMAIL}">{EMAIL}</a>'

def tile(p, cls, r, extra_attr=''):
    return f'''<a class="tile {cls}" href="{r}projects/{p[0]}.html"{extra_attr}>
  <figure><div class="frame">{img(hero_img(p), p[1] + ', ' + p[2].lower() + ' by ' + BIZ, r)}</div>
  <figcaption><b>{e(p[1])}</b><span>{e(p[2])}</span></figcaption></figure>
</a>'''

def svc_item(href, h, p):
    return f'<li><a href="{href}"><div><h3>{h}</h3><p>{p}</p></div>{ARROW}</a></li>'

def cta_band(r, cls='', title='Tell us about your project', lead='A short conversation is enough to understand your space, your style and your budget. We will tell you honestly what we can do and what it will take.', panel=False):
    pc = 'panel ' if panel else ''
    return f'''<section class="{pc}section {cls}">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">{title}</h2><p class="lead">{lead}</p></div>
    <div class="a">
      <a class="btn" href="{r}contact.html">Contact Us</a>
      <p>{contact_lines(r)}<br><span class="muted">{ADDR1}, Winnipeg</span></p>
    </div>
  </div>
</section>'''

def word_hero(word, tag, lead='', after=''):
    letters = ''.join(f'<span style="--i:{i}">{"&nbsp;" if c == " " else c}</span>' for i, c in enumerate(word))
    lead_html = f'<p class="lead pp-lead">{lead}</p>' if lead else ''
    return f'''<section class="page-hero pp-hero">
  <div class="wrap">
    <p class="pp-word" aria-hidden="true"><span class="fit" style="--n:{len(word)}">{letters}</span></p>
    <h1 class="pp-tag">{tag}</h1>
    {lead_html}{after}
  </div>
</section>'''

def stickers(items):
    return '<div class="stickers" aria-hidden="true">' + ''.join(f'<span class="sticker s{j}">{x}</span>' for j, x in enumerate(items)) + '</div>'

def ticker(items, cls=''):
    row = ''.join(f'<span>{x}</span><i>&#10022;</i>' for x in items)
    return f'<div class="ticker {cls}" aria-hidden="true"><div class="tk-track">{row}{row}</div></div>'

def subnav(label, links, r=''):
    a = ''.join(f'<a href="#{h}"><span class="lg">{l}</span><span class="sm">{sh}</span></a>' for h, l, sh in links)
    return f'<nav class="pp-subnav" aria-label="{label}">{a}<a class="q" href="{r}contact.html"><span class="lg">Get a quote</span><span class="sm">Quote</span></a></nav>'

TICKER = ['UV marble sheets', 'Fluted wall panels', 'LVP flooring', 'Kitchen cabinets', 'Lighting &amp; fixtures', 'Design', 'Supply', 'Installation']

PRODUCTS = [
 ('uv-marble-sheets', 'UV Marble Sheets', 'High-gloss, marble-look wall sheets for feature walls, backsplashes and bathrooms. Lightweight, waterproof and quick to install. Five colours available.', 'products/uv-marble-range'),
 ('fluted-wall-panels', 'Fluted Wall Panels', 'Fluted wall panels in wood and marble looks that add depth, texture and warmth to living rooms, bedrooms and offices. Five finishes available.', 'products/fluted-room'),
 ('lvp-flooring', 'LVP Flooring', 'Luxury vinyl plank flooring with a waterproof core and realistic wood grain, ideal for living areas, basements and kitchens. Four finishes available.', 'products/lvp-range'),
 ('kitchen-cabinets', 'Kitchen Cabinets', 'Modern cabinetry in high-gloss, matte and wood-look finishes, paired with backsplashes and lighting for a complete kitchen upgrade.', 'kitchen-backsplash-after'),
 ('lighting-fixtures', 'Lighting, Electrical and Plumbing Fixtures', 'LED strips, pendants, sconces and backlit mirrors, plus modern switches, faucets, shower systems and vanity fixtures.', 'bathroom-shower-after'),
 ('furnishings', 'Modern Home Furnishings', 'Media consoles, accent furniture and finishing pieces that complete the look of a newly renovated space.', 'living-room-marble-oak'),
]

PROMISE = [('truck', 'Delivery in Winnipeg', 'Materials delivered to your home or job site.'),
           ('tools', 'Professional installation', 'Supply only, or supply and installation by our team.'),
           ('gem', 'Quality materials', 'Modern, durable products chosen for real homes.'),
           ('chat', 'Excellent customer service', 'Clear advice from first visit to final walkthrough.')]
def promise():
    return '<ul class="promise">' + ''.join(f'<li>{ICONS[i]}<div><b>{t}</b>{d}</div></li>' for i, t, d in PROMISE) + '</ul>'

# What clients can expect, in the company's own voice (not attributed to clients).
# Add genuine client reviews here only with the client's permission.
# Real Google reviews, copied word for word from the Google Business Profile (update when new reviews arrive).
# Only reviews with written text are quoted; the rating and count cover all reviews.
GOOGLE = dict(rating='5.0', count=5, url='https://share.google/qXFSHJYLELW8iyXcj', as_of='December 2026')
GREVIEWS = [
 ('Curtis P.', 'Honestly, couldn\u2019t be happier with the experience! The team was great to work with, very professional, friendly, and easy to communicate with. They listened to what I wanted, paid attention to the little details\u2026'),
 ('Lady', 'The material was perfect when it arrived!! I had the best experience ever and would recommend to everyone who also needs home renovations'),
]
STARS = '<span class="stars" aria-hidden="true">\u2605\u2605\u2605\u2605\u2605</span>'
def g_badge(cls='g-badge'):
    return f'<a class="{cls}" href="{GOOGLE["url"]}" target="_blank" rel="noopener">{STARS}<b>{GOOGLE["rating"]}</b><span>on Google</span></a>'
def google_reviews_section(r, panel=True):
    cards = ''.join(f'<figure class="g-review"><div class="g-top">{STARS}<span class="g-src">Google review</span></div><blockquote><p>{e(t)}</p></blockquote><figcaption><b>{e(n)}</b><span>{GOOGLE["as_of"]}</span></figcaption></figure>' for n, t in GREVIEWS)
    pc = 'panel ' if panel else ''
    return f'''<section class="{pc}section stone" id="google-reviews">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">What clients say</h2><div class="g-score"><b>{GOOGLE["rating"]}</b><div>{STARS}<span>Rated {GOOGLE["rating"]} out of 5 on Google</span></div></div></div>
    <div class="g-grid">{cards}</div>
    <div class="btn-row" style="margin-top:28px"><a class="btn" href="{GOOGLE["url"]}" target="_blank" rel="noopener">Read all reviews on Google</a><a class="btn ghost" href="{GOOGLE["url"]}" target="_blank" rel="noopener">Write a review</a></div>
  </div>
</section>'''

PROMISES = [
 ('Feature walls that look high-end', 'Marble sheets and fluted panels installed with clean, precise joints, and a tidy site at the end of every day.', 'Living rooms and feature walls'),
 ('The right floor for the room', 'Honest advice on flooring for basements and busy family spaces, with waterproof LVP installed properly from the subfloor up.', 'Basements and flooring'),
 ('We listen first', 'From the first visit we listen to what you want, explain the options clearly and deliver what we agreed.', 'Kitchens and bathrooms'),
 ('First impressions for your business', 'Receptions and offices that look professional, planned around people who are still working there.', 'Commercial interiors'),
]
def reviews_section(r, panel=True):
    q = ''.join(f'''<figure class="quote"><blockquote><p>{e(d)}</p></blockquote><figcaption><b>{e(t)}</b><span class="ctx">{c}</span></figcaption></figure>''' for t, d, c in PROMISES)
    pc = 'panel ' if panel else ''
    return f'''<section class="{pc}section" id="reviews">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Why clients choose Sleek</h2><div class="head-aside"><div class="q-nav"><button class="q-btn" type="button" data-dir="-1" aria-label="Previous">{CHEV}</button><button class="q-btn next" type="button" data-dir="1" aria-label="Next">{CHEV}</button></div><a class="text-link" href="{r}contact.html">Talk to us</a></div></div>
    <div class="quotes" tabindex="0" role="group" aria-label="Why clients choose Sleek, scrollable">{q}</div>
  </div>
</section>'''

# ================================================================== HOME
HOME_FAQ = [  # (question, answer html, answer text for schema)
 ('Where is Sleek Home Design & Renovation located?',
  'We are at 597 Jackson Ave, Winnipeg, MB R3M 2J2. Call <a href="tel:+14315886789">+1 (431) 588-6789</a> or email <a href="mailto:sleekhomereno@gmail.com">sleekhomereno@gmail.com</a>.',
  'We are at 597 Jackson Ave, Winnipeg, MB R3M 2J2. Call +1 (431) 588-6789 or email sleekhomereno@gmail.com.'),
 ('Do you work across Winnipeg?',
  'Yes. We renovate homes and businesses across Winnipeg and deliver materials across the city.',
  'Yes. We renovate homes and businesses across Winnipeg and deliver materials across the city.'),
 ('What renovation services do you offer in Winnipeg?',
  'Design, supply and installation of <a href="feature-wall-winnipeg.html">feature walls and TV walls</a>, <a href="kitchen-renovation-winnipeg.html">kitchens</a>, <a href="bathroom-renovation-winnipeg.html">bathrooms</a>, <a href="staircase-renovation-winnipeg.html">staircases</a>, <a href="lvp-flooring-winnipeg.html">flooring</a> and <a href="commercial-renovation-winnipeg.html">commercial interiors</a>.',
  'Design, supply and installation of feature walls and TV walls, kitchens, bathrooms, staircases, flooring and commercial interiors.'),
 ('Can I buy renovation materials in Winnipeg without installation?',
  'Yes. <a href="uv-marble-sheets-winnipeg.html">UV marble sheets</a>, <a href="fluted-wall-panels-winnipeg.html">fluted wall panels</a>, <a href="lvp-flooring-winnipeg.html">LVP flooring</a>, kitchen cabinets, lighting and fixtures are available supply only, with delivery in Winnipeg.',
  'Yes. UV marble sheets, fluted wall panels, LVP flooring, kitchen cabinets, lighting and fixtures are available supply only, with delivery in Winnipeg.'),
 ('What are your business hours?',
  'Monday to Friday 10 a.m.&ndash;6 p.m., Saturday 11 a.m.&ndash;6 p.m., closed Sunday. You are welcome to visit us at 597 Jackson Ave during these hours.',
  'Monday to Friday 10 a.m. to 6 p.m., Saturday 11 a.m. to 6 p.m., closed Sunday. You are welcome to visit us at 597 Jackson Ave during these hours.'),
 ('How do I get a renovation quote in Winnipeg?',
  'Call or email us, or use the <a href="contact.html">contact form</a>. Share a few photos and measurements of your space and we will arrange a conversation and a visit.',
  'Call or email us, or use the contact form. Share a few photos and measurements of your space and we will arrange a conversation and a visit.'),
]
def build_home():
    r = ''
    byslug = {p[0]: p for p in P}
    home_work = [('black-marble-media-wall', 'a'), ('oak-and-glass-staircase', 'b'), ('grey-marble-bathroom', 'c'), ('grey-marble-reception', 'd')]
    tiles = ''.join(tile(byslug[s], c, r) for s, c in home_work)
    body = f'''<div class="stack">
<section class="hero panel">
  <figure class="hero-media">{img('living-room-marble-oak', 'Bright living room with a white marble feature wall, oak fluted panels and a floating backlit console by ' + BIZ, r, cls='fx', lazy=False, sizes='100vw')}</figure>
  <div class="wrap hero-copy">
    <h1><span class="h1-kicker">Home renovation &amp; premium materials in Winnipeg</span>Modern living. Beautiful spaces.</h1>
    <p class="lead">{BIZ} is your Winnipeg destination for modern home design, renovation solutions and premium construction materials, from flooring and UV marble sheets to kitchen cabinets, wall panels, lighting and fixtures.</p>
    <div class="btn-row"><a class="btn" href="contact.html">Contact Us</a><a class="btn ghost" href="products.html">Explore Our Products</a></div>
  </div>
  {ticker(TICKER, 'on-hero')}
</section>
<section class="panel section pp-gold mission">
  {stickers(['Design', 'Supply', 'Install', 'Winnipeg'])}
  <div class="wrap">
    <span class="eyebrow">Our mission</span>
    <h2 class="pp-giant mission-t">Quality, affordability &amp; modern luxury in every space</h2>
    <div class="mission-grid">
      <ul class="facts">
        <li><b>Design, supply and installation</b>One team from the first idea to the final fixture.</li>
        <li><b>Premium materials in one place</b>UV marble sheets, fluted wall panels, LVP flooring, cabinets, lighting and fixtures.</li>
        <li><b>Winnipeg, Manitoba</b>Based at {ADDR1}, with delivery across Winnipeg.</li>
      </ul>
      <div class="mission-c"><p>We transform everyday rooms into modern, beautifully finished spaces for homes and businesses. Because we supply the materials ourselves, you get premium finishes at fair prices, installed by people who know the products inside out.</p><a class="btn" href="about.html">About Sleek</a></div>
    </div>
  </div>
</section>
<section class="panel section stone-2" id="products">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Premium materials, ready for your project</h2><a class="text-link" href="products.html">All products</a></div>
    <div class="pp-cards row3">{range_cards(r, 'products.html')}</div>
    <div class="also"><span>Also available</span><a class="pill line" href="kitchen-cabinets-winnipeg.html">Kitchen cabinets</a><a class="pill line" href="flooring-store-winnipeg.html">Flooring store</a><a class="pill line" href="lighting-fixtures-winnipeg.html">Lighting &amp; fixtures</a><a class="pill line" href="bathroom-vanities-winnipeg.html">Bathroom vanities</a></div>
  </div>
</section>
<section class="panel section" id="services">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Different spaces. Same commitment.</h2><a class="text-link" href="services.html">All services</a></div>
    <div class="svc-groups"><div class="svc-group"><figure>{img('living-dark-marble', 'Living room renovation by ' + BIZ, r)}</figure><h3>For homeowners</h3><p>Living rooms, kitchens, bathrooms, staircases and basements, finished with modern materials by one hands-on team from the first visit to the final walkthrough.</p><ul class="svc-list">{svc_item('feature-wall-winnipeg.html', 'Living rooms and feature walls', 'Marble media walls, fluted panels, floating consoles and LED lighting.')}{svc_item('kitchen-renovation-winnipeg.html', 'Kitchens and bathrooms', 'Cabinets, marble backsplashes, walk-in showers, vanities and fixtures.')}{svc_item('staircase-renovation-winnipeg.html', 'Staircases and flooring', 'Stair cladding, glass balustrades, LVP and laminate flooring.')}{svc_item('basement-renovation-winnipeg.html', 'Basement renovation', 'Basement finishing with waterproof flooring, lighting, feature walls and bathrooms.')}</ul></div><div class="svc-group"><figure>{img('boardroom-grey-marble', 'Commercial boardroom by ' + BIZ, r)}</figure><h3>For businesses</h3><p>Offices, receptions, boardrooms and corridors that make a strong first impression, planned around people who are still working there.</p><ul class="svc-list">{svc_item('commercial-renovation-winnipeg.html', 'Commercial interiors', 'Reception desks, feature walls, boardrooms and corridors.')}{svc_item('products.html', 'Supply of premium materials', 'Flooring, panels, marble sheets, cabinets, lighting and fixtures.')}{svc_item('services.html#design-supply-install', 'Design, supply and installation', 'One accountable team for the look, the materials and the build.')}</ul></div></div>
  </div>
</section>
<section class="panel section stone-2" id="work">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Selected work</h2><a class="text-link" href="work.html">See all projects</a></div>
    <div class="work">{tiles}</div>
  </div>
</section>
<section class="panel section dark">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">How a project runs</h2></div>
    <div class="steps">
      <div class="step"><h3>Consultation and site visit</h3><p>We start with a call, then a visit. We want to understand your space, your style and what has to stay within budget.</p></div>
      <div class="step"><h3>Design and material selection</h3><p>We help you choose finishes, from marble sheets and wall panels to flooring and fixtures, and price the work clearly before anything is signed.</p></div>
      <div class="step"><h3>Supply and installation</h3><p>Materials are delivered and our team installs them, with one point of contact and a schedule you can plan around.</p></div>
      <div class="step"><h3>Walkthrough and handover</h3><p>We finish with a detailed walkthrough, a clean site and care advice so your new space stays beautiful.</p></div>
    </div>
  </div>
</section>
{google_reviews_section(r)}
{reviews_section(r)}
<section class="panel section stone-2" id="winnipeg-faq">
  <div class="wrap grid">
    <div style="grid-column:1/6"><span class="eyebrow">Winnipeg, Manitoba</span><h2 class="rise">Renovation questions from Winnipeg homeowners</h2></div>
    <div style="grid-column:6/13"><div class="faq">{''.join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a, _ in HOME_FAQ)}</div></div>
  </div>
</section>
<section class="panel section stone-2">
  <div class="wrap split">
    <div class="t">
      <h2 class="rise">Modern living. Beautiful spaces.</h2>
      <p class="measure">{BIZ} brings design, materials and installation together under one roof. We specialize in UV marble sheets, fluted wall panels, LVP flooring, kitchen cabinets, acoustic and decorative wall panels, lighting, electrical and plumbing fixtures, and modern home furnishings.</p>
      <p class="lead" style="max-width:26ch">Quality. Affordability. Modern luxury.</p>
      <a class="btn ghost" href="about.html">About Sleek</a>
    </div>
    <div class="m"><figure>{img('living-room-dark-fluted', 'Living room with a white marble wall, charcoal fluted panels and LED lighting', r)}</figure></div>
  </div>
</section>
{cta_band(r, panel=True)}
</div>'''
    extra = f'<link rel="preload" as="image" href="assets/img/living-room-marble-oak.webp" imagesrcset="{srcset_of("living-room-marble-oak", "")}" imagesizes="100vw" fetchpriority="high">\n'
    page('index.html', 'Home Renovation Winnipeg | Sleek Home Design & Renovation',
         'Home renovation in Winnipeg: feature walls, kitchens, bathrooms, stairs and flooring, plus UV marble sheets, fluted panels and LVP flooring. Supply and install.',
         'index.html', body, r, main_cls='main flush', extra_head=extra,
         ld=[business_ld(), {"@context": "https://schema.org", "@type": "WebSite", "name": BIZ, "url": SITE, "inLanguage": "en-CA", "publisher": {"@id": BIZ_ID}},
             faq_ld([(q, t) for q, _, t in HOME_FAQ])])

# ================================================================== WORK
def build_work():
    r = ''
    tiles = ''.join(tile(p, f'p{(i % 6) + 1}', r, f' data-cat="{p[3]}"') for i, p in enumerate(P))
    fbtns = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in CATS)
    body = f'''{word_hero('OUR WORK', 'Home renovation projects in Winnipeg &middot; Before &amp; after', 'Living rooms, kitchens, bathrooms, staircases, floors and commercial interiors, transformed by our Winnipeg team with the premium materials we supply and install.', f'<div class="filters" role="group" aria-label="Filter projects">{fbtns}</div>')}
<section class="section tight" style="padding-top:0">
  <div class="wrap"><div class="work index">{tiles}</div></div>
</section>
<section class="section stone">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">Planning something similar?</h2><p class="lead">We would rather have a short conversation early than a long one late. Tell us what you are thinking about.</p></div>
    <div class="a"><a class="btn" href="contact.html">Contact Us</a></div>
  </div>
</section>'''
    page('work.html', 'Renovation Projects Winnipeg | Before & After | Sleek Home', 'Before and after renovation projects by Winnipeg\'s Sleek Home Design & Renovation: feature walls, kitchens, bathrooms, stairs, flooring and offices.', 'work.html', body, r, ld=[crumbs_ld([('Our work', 'work.html')])])

# ================================================================== PROJECT PAGES
def build_projects():
    r = '../'
    for i, p in enumerate(P):
        prev, nxt = P[i - 1], P[(i + 1) % len(P)]
        scope = ''.join(f'<li>{e(s)}</li>' for s in p[7])
        if p[5]:
            aw, ah = dims(f'{p[4]}-after')
            tall = ' tall' if ah > aw * 0.9 else ''
            compare = f'''<figure class="full{tall}" style="background:none">
  <div class="compare" style="--pos:50%;aspect-ratio:{aw}/{ah}">
    <img class="after" src="{r}assets/img/{p[4]}-after.webp" srcset="{srcset_of(p[4] + '-after', r)}" sizes="(max-width: 900px) 100vw, 60vw" alt="{e(p[1])} after renovation" loading="lazy" decoding="async">
    <img class="before" src="{r}assets/img/{p[4]}-before.webp" srcset="{srcset_of(p[4] + '-before', r)}" sizes="(max-width: 900px) 100vw, 60vw" alt="{e(p[1])} before renovation" loading="lazy" decoding="async">
    <span class="bar"></span><span class="knob">{KNOB}</span><span class="tag b">Before</span><span class="tag a">After</span>
    <input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after">
  </div>
  <figcaption class="compare-cap"><span>Drag to compare before and after</span><span>{e(p[2])}</span></figcaption>
</figure>'''
            gal = [f'{p[4]}-before', f'{p[4]}-after']
        else:
            compare = ''
            gal = []
        gal += EXTRA.get(p[0], [])
        gimgs = ''.join(f'<figure>{img(g, p[1] + (" before" if g.endswith("-before") else ""), r)}</figure>' for g in gal)
        body = f'''<section class="page-hero with-media">
  <div class="wrap">
    <p class="kicker"><a href="{r}work.html">Work</a><span aria-hidden="true">/</span><span>{e(p[2])}</span></p>
    <h1>{e(p[1])}</h1>
  </div>
</section>
<div class="wrap proj-hero"><figure>{img(hero_img(p), p[1] + ' by ' + BIZ + ', Winnipeg', r, cls='fx', lazy=False, sizes='100vw')}</figure></div>
<section class="wrap">
  <div class="proj-meta">
    <div class="t"><p class="lead">{e(p[6])}</p></div>
    <div class="d">
      <dl><dt>Project</dt><dd>{e(p[2])}</dd><dt>Materials</dt><dd>{e(p[8])}</dd><dt>Service</dt><dd>Design, supply and installation</dd><dt>Company</dt><dd>{BIZ}, Winnipeg, MB</dd></dl>
      <h2 class="sub">Scope of work</h2>
      <ul class="highlights">{scope}</ul>
    </div>
  </div>
  <div class="gallery">{compare}{gimgs}</div>
  <nav class="proj-nav" aria-label="More projects">
    <a href="{prev[0]}.html"><small>Previous project</small><b>{e(prev[1])}</b></a>
    <a class="next" href="{nxt[0]}.html"><small>Next project</small><b>{e(nxt[1])}</b></a>
  </nav>
</section>
{cta_band(r, 'stone', 'Want a space like this in Winnipeg?', 'Tell us about your room and we will suggest materials, finishes and a clear price for supply and installation.')}'''
        page(f'projects/{p[0]}.html', (lambda t: t + ' | Sleek Home' if len(t) <= 58 else t)(f'{p[1]} | {p[2]} Winnipeg'), (lambda d: d if len(d) <= 158 else d[:d.rfind(' ', 0, 154)].rstrip(',;: ') + '…')(f"{p[2]} by Winnipeg's Sleek Home: " + p[6][0].lower() + p[6][1:]), 'work.html', body, r,
             ld=[crumbs_ld([('Our work', 'work.html'), (p[1], f'projects/{p[0]}.html')])])

# ================================================================== SERVICES
SERVICES = [
 ('living-rooms', 'Living rooms and feature walls', 'Homeowners who want a living room that feels finished and modern.',
  ['The living room is where a home makes its first impression. We turn plain walls into focal points with full-height marble media walls, fluted wood or charcoal panels, floating consoles and warm LED lighting.',
   'Because we supply the UV marble sheets and wall panels ourselves, you can mix colours and textures freely, and we install everything with clean, precise joints.'],
  ['Marble-look media and fireplace walls', 'Fluted, slatted and acoustic wall panels', 'Floating TV consoles and shelving', 'LED cove, strip and backlighting', 'Flooring to finish the room'], 'living-black-marble-wall-after'),
 ('kitchens-bathrooms', 'Kitchens and bathrooms', 'Homeowners updating the hardest-working rooms in the house.',
  ['Kitchens and bathrooms date fastest. We replace tired cabinets and tile with modern cabinetry, waterproof marble backsplashes and wall finishes, and new fixtures, often without the mess of a full gut renovation.',
   'In bathrooms we build walk-in showers with glass enclosures and lit niches, and finish them with vanities, backlit mirrors and coordinated plumbing fixtures.'],
  ['Kitchen cabinets in gloss, matte and wood-look finishes', 'UV marble sheet backsplashes and shower walls', 'Walk-in showers and glass enclosures', 'Vanities, mirrors and plumbing fixtures', 'Under-cabinet and accent lighting'], 'kitchen-backsplash-after'),
 ('stairs-flooring', 'Staircases and flooring', 'Homeowners replacing carpet, worn treads or tired floors.',
  ['Staircases are one of the most visible parts of a home. We replace carpet and worn treads with modern cladding, add marble-look walls, wood slat screens, glass balustrades and LED step lighting.',
   'On floors we install laminate and waterproof LVP flooring across living areas, basements and kitchens, with proper preparation, trims and transitions.'],
  ['Stair tread and riser cladding', 'Glass balustrades and slat screens', 'LED step lighting', 'LVP and laminate flooring', 'Basement and open-plan floors'], 'staircase-glass-after'),
 ('commercial', 'Commercial interiors', 'Offices, clinics, studios and retail spaces.',
  ['A reception or boardroom tells clients who you are before anyone speaks. We design and build marble reception desks, feature walls, fluted panel accents and corridors that feel polished and professional.',
   'Commercial work runs to a calendar, so we plan the sequence carefully and keep your space safe, tidy and usable while we work.'],
  ['Reception desks and feature walls', 'Boardrooms and meeting rooms', 'Corridors and common areas', 'Acoustic wall panels', 'Commercial flooring and lighting'], 'reception-marble-desk'),
 ('design-supply-install', 'Design, supply and installation', 'Anyone who wants one accountable team for the whole job.',
  ['You can come to us for materials only, or for the complete project. We help you choose finishes, supply every product from our own range and install them with our team, so there is one point of contact and no finger-pointing.',
   'Prefer to use your own installer? We are happy to supply materials, with delivery in Winnipeg.'],
  ['Design advice and material selection', 'Supply of premium materials', 'Delivery in Winnipeg', 'Professional installation', 'Final walkthrough and care advice'], 'living-room-dark-fluted'),
]
FAQ = [
 ('Do you supply materials only, or install them too?', 'Both. You can buy materials from us for your own installer, or we can handle design, supply and installation as one project.'),
 ('Do you deliver?', 'Yes, we offer delivery in Winnipeg. Ask us about delivery to your area when you get in touch.'),
 ('What are UV marble sheets?', 'UV marble sheets are lightweight wall panels with a high-gloss, UV-cured surface printed to look like natural marble. They are waterproof, easy to clean and far quicker to install than stone, which makes them popular for feature walls, backsplashes and bathrooms.'),
 ('What is LVP flooring and where should I use it?', 'LVP (luxury vinyl plank) flooring has a waterproof core with a realistic wood-grain surface. It is stable and hard-wearing, which makes it a strong choice for basements, kitchens, bathrooms and busy family areas.'),
 ('Do you work on commercial spaces?', 'Yes. We design and finish receptions, offices, boardrooms and corridors, and plan the work around people who are still using the space.'),
 ('How do we get started?', 'Call or email us, or send the form on our contact page. Tell us about the space and what you have in mind, and we will arrange a conversation and a visit.'),
]
def faq_html():
    return '<div class="faq">' + ''.join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in FAQ) + '</div>'

SVC_LINKS = {
 'living-rooms': '<a href="feature-wall-winnipeg.html">Feature walls and TV walls in Winnipeg</a>',
 'kitchens-bathrooms': '<a href="kitchen-renovation-winnipeg.html">Kitchen renovation in Winnipeg</a> &middot; <a href="kitchen-cabinets-winnipeg.html">Kitchen cabinets</a> &middot; <a href="bathroom-renovation-winnipeg.html">Bathroom renovation in Winnipeg</a> &middot; <a href="bathroom-vanities-winnipeg.html">Bathroom vanities</a>',
 'stairs-flooring': '<a href="staircase-renovation-winnipeg.html">Staircase renovation in Winnipeg</a> &middot; <a href="flooring-store-winnipeg.html">Flooring store in Winnipeg</a> &middot; <a href="basement-renovation-winnipeg.html">Basement renovation in Winnipeg</a>',
 'commercial': '<a href="commercial-renovation-winnipeg.html">Commercial renovation in Winnipeg</a>',
 'design-supply-install': '<a href="products.html">Browse our products</a> &middot; <a href="lighting-fixtures-winnipeg.html">Lighting and fixtures</a>',
}
def build_services():
    r = ''
    blocks = ''
    for i, (sid, t, who, paras, scope, im) in enumerate(SERVICES):
        ps = ''.join(f'<p>{x}</p>' for x in paras)
        sc = ''.join(f'<li>{x}</li>' for x in scope)
        blocks += f'''<div class="svc-detail" id="{sid}">
  <div class="t"><span class="svc-n">{i + 1:02d}</span><h2>{t}</h2><p class="who">{who}</p></div>
  <div class="d">{ps}<h3>Typical scope</h3><ul>{sc}</ul><p class="svc-more">{SVC_LINKS[sid]}</p></div>
  <div class="m"><figure>{img(im, t + ' by ' + BIZ, r)}</figure></div>
</div>'''
    body = f'''{word_hero('SERVICES', 'Home renovation services in Winnipeg &middot; Design, supply &amp; installation', 'Whether you are updating one wall or a whole floor, you work with one team that designs, supplies and installs, using premium materials from our own range.')}
{ticker(TICKER)}
<section class="section tight" style="padding-top:0">
  <div class="wrap">{promise()}</div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">{blocks}</div>
</section>
<section class="section stone-2">
  <div class="wrap grid">
    <div style="grid-column:1/5"><h2 class="rise">Questions we often hear</h2></div>
    <div style="grid-column:6/13">{faq_html()}</div>
  </div>
</section>
<section class="section">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">Have a project in mind?</h2><p class="lead">Tell us about the space and what you are hoping to achieve. Every message is read and answered by our team.</p></div>
    <div class="a"><a class="btn" href="contact.html">Contact Us</a><p>{contact_lines()}</p></div>
  </div>
</section>
{subnav('Services', [('living-rooms', 'Living rooms', 'Living'), ('kitchens-bathrooms', 'Kitchens &amp; baths', 'Kitchens'), ('stairs-flooring', 'Stairs &amp; floors', 'Floors'), ('commercial', 'Commercial', 'Office')])}'''
    page('services.html', 'Home Renovation Services Winnipeg | Sleek Home Design & Renovation',
         'Home renovation services in Winnipeg: feature walls, kitchens, bathrooms, staircases, flooring and commercial interiors. Design, supply and installation.',
         'services.html', body, r, ld=[crumbs_ld([('Services', 'services.html')]), faq_ld(FAQ)])

# ================================================================== PRODUCTS
RANGES = [
 dict(id='uv-marble-sheets', name='UV Marble Sheets', short='UV Marble', count='5 colours', tone='ink',
  lead='The look of polished natural marble, without the weight, cost or downtime of stone. Our UV marble sheets have a high-gloss, UV-cured surface that is waterproof, easy to clean and quick to install.',
  stickers=['Waterproof', 'High gloss', 'Easy to clean', 'Light &amp; quick to fit'],
  floats=[('products/uv-nero-black', 'a'), ('products/uv-calacatta-white', 'b'), ('products/uv-pietra-grey', 'c')],
  gallery=['products/uv-marble-range', 'marble-tv-wall', 'living-dark-marble'],
  acc=[('Where to use it', 'TV and feature walls, kitchen backsplashes, bathroom and shower walls, reception desks and commercial interiors. Anywhere you want the luxury of marble on a wall.'),
       ('Why customers choose it', 'A mirror-like UV-cured finish, realistic veining, a fully waterproof surface and a fraction of the weight of stone. It wipes clean with a soft cloth and resists everyday stains.'),
       ('Installation', 'Sheets are fixed directly to a flat, prepared wall with adhesive and finished with matching trims. Most feature walls are completed in a day. Supply only, or supply and installation by our team.'),
       ('Delivery and pricing', 'We deliver across Winnipeg. Pricing depends on the colour, the number of sheets and trims. Call or email us for a quote.')],
  colours=[('products/uv-nero-black', 'Nero Black', 'Deep black with fine white veining. Dramatic behind a TV or in a powder room.', '#141414'),
           ('products/uv-pietra-grey', 'Pietra Grey', 'Soft warm grey with gentle movement. Calm and easy to pair with oak.', '#8C8780'),
           ('products/uv-graphite-vein', 'Graphite Vein', 'Charcoal grey with bold white veins for a striking modern feature wall.', '#3E3E40'),
           ('products/uv-calacatta-white', 'Calacatta White', 'Bright white with soft grey and gold veining. Classic, light and luxurious.', '#E8E3DA'),
           ('products/uv-arabescato-white', 'Arabescato White', 'Crisp white with dramatic grey veining for bathrooms and kitchens.', '#DEDBD6')]),
 dict(id='fluted-wall-panels', name='Fluted Wall Panels', short='Fluted Panels', count='5 finishes', tone='gold',
  lead='Fluted panels bring rhythm, depth and warmth to a plain wall. Choose a natural wood look for warmth or a marble look for elegance, and combine them with UV marble sheets and LED lighting.',
  stickers=['Wood look', 'Marble look', 'Adds depth', 'Easy to fit'],
  floats=[('products/fluted-range', 'a'), ('products/fluted-natural-oak', 'b'), ('products/fluted-matte-black', 'c')],
  gallery=['products/fluted-room', 'products/fluted-range', 'boardroom-dark-fluted'],
  acc=[('Where to use it', 'Living room and TV walls, headboard walls, hallways, offices, boardrooms and reception areas.'),
       ('Why customers choose it', 'Fluted texture adds shadow and depth that a flat wall cannot. The panels are lightweight, durable and easy to keep clean, and look great with hidden LED strips.'),
       ('Installation', 'Panels are fixed to the wall and finished with trims. They pair well with UV marble sheets for a two-tone feature wall. Supply only, or supply and installation by our team.'),
       ('Delivery and pricing', 'We deliver across Winnipeg. Pricing depends on the finish and wall size. Call or email us for a quote.')],
  colours=[('products/fluted-ash-grey-oak', 'Ash Grey Oak', 'A soft grey wood grain that feels modern and calm.', '#9A948C'),
           ('products/fluted-matte-black', 'Matte Black', 'Bold, sleek and dramatic. Perfect for TV walls and offices.', '#1B1B1B'),
           ('products/fluted-natural-oak', 'Natural Oak', 'Warm honey oak for a natural, inviting look.', '#B98A5A'),
           ('products/fluted-gloss-white-marble', 'Gloss White Marble', 'Bright white marble look for a light, elegant wall.', '#ECEAE6'),
           ('products/fluted-grey-marble', 'Grey Marble', 'Grey marble look with soft veining for a refined finish.', '#8F8F8F')]),
 dict(id='lvp-flooring', name='LVP Flooring', short='LVP Flooring', count='4 finishes', tone='stone',
  lead='Luxury vinyl plank flooring combines the warmth of real wood with a waterproof, hard-wearing core. It is quiet and comfortable underfoot and made for real family life.',
  stickers=['Waterproof', 'Realistic grain', 'Pet friendly', 'Easy care'],
  floats=[('products/lvp-warm-oak', 'a'), ('products/lvp-natural-light-oak', 'b'), ('products/lvp-honey-oak', 'c'), ('products/lvp-weathered-grey', 'd')],
  gallery=['products/lvp-room', 'products/lvp-range', 'oak-flooring-lounge'],
  acc=[('Where to use it', 'Living rooms, bedrooms, basements, kitchens, hallways and open-plan spaces. Its waterproof core makes it a strong choice below grade.'),
       ('Why customers choose it', 'A realistic wood-grain surface, a waterproof core, and a finish that stands up to kids, pets and daily traffic. Easy to sweep and mop.'),
       ('Installation', 'We prepare the subfloor, lay the planks and finish with trims and transitions. Supply only, or supply and installation by our team.'),
       ('Delivery and pricing', 'We deliver across Winnipeg. Pricing depends on the finish and floor area. Call or email us for a quote.')],
  colours=[('products/lvp-warm-oak', 'Warm Oak', 'A rich mid-brown oak that makes any room feel cosy.', '#8A5F3C'),
           ('products/lvp-natural-light-oak', 'Natural Light Oak', 'Pale natural oak that keeps rooms bright and open.', '#C9A57E'),
           ('products/lvp-honey-oak', 'Honey Oak', 'Golden honey tones with a classic, timeless feel.', '#B07A45'),
           ('products/lvp-weathered-grey', 'Weathered Grey', 'Grey-washed oak for a cool, contemporary look.', '#8E8A84')]),
]
PFAQ = [
 ('Do you sell products without installation?', 'Yes. You can buy UV marble sheets, fluted wall panels and LVP flooring for your own installer, or we can supply and install them for you.'),
 ('Can I see the colours in person?', 'Yes. Visit us at 597 Jackson Ave in Winnipeg or ask us to bring samples when we visit your home.'),
 ('Are UV marble sheets waterproof?', 'Yes. The sheets have a sealed, UV-cured surface that is waterproof and easy to clean, which makes them suitable for bathrooms, showers and kitchen backsplashes.'),
 ('Can fluted panels and marble sheets be combined?', 'Absolutely. Many of our feature walls combine a marble sheet centre with fluted panels on each side and LED lighting.'),
 ('Is LVP flooring good for basements?', 'Yes. LVP has a waterproof core, so it is a popular choice for basements, kitchens and busy family spaces.'),
 ('Do you deliver?', 'Yes, we deliver across Winnipeg. Ask us about delivery to your area when you get in touch.'),
]

def range_cards(r, base=''):
    cards = ''
    for i, g in enumerate(RANGES, 1):
        fl = ''.join(f'<div class="pp-float f-{k}" data-speed="{0.06 + 0.04 * j:.2f}"><div class="bob">{img(s, g["name"] + " from " + BIZ, r, cls="fx", sizes="(max-width: 900px) 50vw, 25vw")}</div></div>' for j, (s, k) in enumerate(g['floats']))
        cards += f'''<article class="pp-card t-{g["tone"]} n{len(g["floats"])}">
  <div class="pp-card-top"><span class="n">{i:02d}</span><h2>{g["name"]}</h2></div>
  <div class="pp-stage">{fl}</div>
  <div class="pp-pills"><a class="pill" href="{base}#{g["id"]}">Discover</a><span class="pill soft">{g["count"]}</span><a class="pill solid" href="{r}contact.html">Get a quote</a></div>
</article>'''
    return cards

def avg(src):
    with _PI.open(os.path.join(OUT, 'assets/img', src + '.webp')) as im:
        w, h = im.size
        c = im.convert('RGB').crop((w // 6, h // 6, w - w // 6, h - h // 6)).resize((1, 1), _PI.BOX).getpixel((0, 0))
    return '#%02X%02X%02X' % tuple(int(v * .82) for v in c)

def build_products():
    r = ''
    tabs = ''.join(f'<li><a href="#{g["id"]}"><span class="n">{i:02d}</span><b>{g["name"]}</b><em>{g["count"]}</em></a></li>' for i, g in enumerate(RANGES, 1))
    cards = range_cards(r)
    sections = ''
    for i, g in enumerate(RANGES, 1):
        st = ''.join(f'<span class="sticker s{j}">{x}</span>' for j, x in enumerate(g['stickers']))
        band_cls = {'ink': 'section ink', 'gold': 'section pp-gold', 'stone': 'section stone'}[g['tone']]
        gal = ''.join(f'<figure class="g{j}">{img(s, g["name"] + " from " + BIZ, r)}</figure>' for j, s in enumerate(g['gallery']))
        acc = ''.join(f'<details class="acc{j % 2}"><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for j, (q, a) in enumerate(g['acc']))
        cols = ''.join(f'''<button class="swatch" type="button" data-name="{e(n)}" data-desc="{e(dsc)}" data-img="{r}assets/img/{s}.webp" data-bg="{avg(s)}" data-range="{g["name"]}"><span class="sw">{img(s, "", r, cls="fx", sizes="160px")}</span><b>{n}</b><span class="plus" aria-hidden="true"></span></button>''' for s, n, dsc, bg in g['colours'])
        sections += f'''<section class="{band_cls} pp-band" id="{g["id"]}">
  <div class="wrap"><p class="pp-kicker">{i:02d} / {g["count"]}</p><h2 class="pp-giant">{g["name"]}</h2></div>
  <div class="stickers" aria-hidden="true">{st}</div>
</section>
<section class="section pp-detail">
  <div class="wrap">
    <div class="pp-gallery">{gal}</div>
    <div class="pp-info">
      <div class="pp-intro"><h3>{g["name"]}</h3><p class="lead">{g["lead"]}</p><p class="svc-more"><a href="{r}{g["id"]}-winnipeg.html">{g["name"]} in Winnipeg: full guide, uses and projects</a></p><div class="btn-row"><a class="btn" href="{r}contact.html">Get a quote</a><a class="btn ghost" href="tel:{PHONES[0][1]}">Call {PHONES[0][0]}</a></div></div>
      <div class="pp-acc">{acc}</div>
    </div>
    <div class="pp-colours"><h3>Choose your {"colour" if "colour" in g["count"] else "finish"} <span>{g["count"]}</span></h3><div class="swatches">{cols}</div></div>
  </div>
</section>'''
    loop = ''.join(f'<a class="mq-item" href="{"#" + pid if pid in [g["id"] for g in RANGES] else r + {"kitchen-cabinets": "kitchen-cabinets-winnipeg.html", "lighting-fixtures": "lighting-fixtures-winnipeg.html"}.get(pid, "contact.html")}"><figure>{img(im, name + " from " + BIZ, r, cls="fx", sizes="320px")}</figure><b>{name}</b></a>' for pid, name, desc, im in PRODUCTS)
    pfaq = '<div class="faq">' + ''.join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in PFAQ) + '</div>'
    body = f'''{word_hero('PRODUCTS', 'UV marble sheets, fluted wall panels &amp; LVP flooring in Winnipeg')}
<section class="section pp-list">
  <div class="wrap pp-grid">
    <aside class="pp-side">
      <p class="lead">Everything you need to finish a room, chosen for quality, durability and modern style at prices that make sense. Supply only, or supply and installation by our team.</p>
      <div class="pp-tabs"><div class="pp-tabs-head"><span>Our ranges</span><span>{len(RANGES)}</span></div><ol>{tabs}</ol><a class="pp-tabs-foot" href="{r}contact.html">Ask about a product {ARROW}</a></div>
    </aside>
    <div class="pp-cards">{cards}</div>
  </div>
</section>
{sections}
<section class="section stone-2 pp-faq">
  <div class="wrap grid">
    <div style="grid-column:1/6"><h2 class="pp-giant sm">FAQ</h2><p class="muted" style="margin-top:18px;max-width:32ch">Still unsure? Call {PHONES[0][0]} or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
    <div style="grid-column:6/13">{pfaq}</div>
  </div>
</section>
<section class="section pp-more">
  <div class="wrap"><h2 class="pp-giant sm">Sleek products</h2></div>
  <div class="marquee"><div class="mq-track">{loop}{loop.replace('<a class="mq-item"', '<a class="mq-item" aria-hidden="true" tabindex="-1"')}</div></div>
</section>
{cta_band(r, 'ink', 'Looking for a specific product?', 'Call or email us with what you need. We will confirm availability, colours and pricing, and arrange delivery or installation.')}
{subnav('Product ranges', [(g['id'], g['short'], {'uv-marble-sheets': 'Marble', 'fluted-wall-panels': 'Panels', 'lvp-flooring': 'Flooring'}[g['id']]) for g in RANGES], r)}
<div class="pp-modal" id="pp-modal" role="dialog" aria-modal="true" aria-labelledby="pp-m-name" hidden>
  <div class="pp-m-in"><figure class="pp-m-img"><img src="" alt=""></figure><div class="pp-m-txt"><p class="pp-kicker" id="pp-m-range"></p><h2 class="pp-giant" id="pp-m-name"></h2><p class="lead" id="pp-m-desc"></p><div class="btn-row"><a class="btn" href="{r}contact.html">Get a quote</a><button class="btn ghost pp-close" type="button">Close</button></div></div></div>
</div>'''
    extra = ''
    page('products.html', 'UV Marble Sheets, Fluted Panels & LVP Flooring Winnipeg | Sleek Home',
         'UV marble sheets (5 colours), fluted wall panels (5 finishes) and LVP flooring (4 finishes) in Winnipeg, plus kitchen cabinets and fixtures.',
         'products.html', body, r, extra_head=extra, ld=[crumbs_ld([('Products', 'products.html')]), faq_ld(PFAQ)])


# ================================================================== ABOUT
def build_about():
    r = ''
    body = f'''{word_hero('ABOUT US', 'About Sleek Home Design &amp; Renovation, Winnipeg', f'{BIZ} is your destination for modern home design, renovation solutions and premium construction materials. We bring design, materials and installation together so every space feels complete.')}
<section class="section tight" style="padding-top:0">
  <div class="wrap">
    <div class="strip" style="margin-top:0">
      <figure>{img('staircase-marble-after', 'Staircase with grey marble wall and LED step lighting', r)}</figure>
      <figure>{img('reception-grey-marble-after', 'Office reception with grey marble wall and oak slats', r)}</figure>
    </div>
  </div>
</section>
<section class="section pp-gold pp-band about-mission">
  {stickers(['Quality', 'Affordability', 'Modern luxury', 'Winnipeg'])}
  <div class="wrap grid">
    <div style="grid-column:1/13"><span class="eyebrow">Our mission</span><h2 class="pp-giant">Quality, affordability &amp; modern luxury</h2></div>
    <div style="grid-column:6/13">
      <p class="lead wide">Our mission is to bring quality, affordability, and modern luxury to every space.</p>
      <p class="measure">We specialize in UV marble sheets, fluted wall panels, LVP flooring, kitchen cabinets, acoustic and decorative wall panels, lighting, electrical and plumbing fixtures, and modern home furnishings. Because we supply the materials as well as install them, we can offer premium finishes at fair prices, and stand behind the result from the first idea to the final walkthrough.</p>
    </div>
  </div>
</section>
<section class="section stone-2">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">How we work</h2></div>
    <div class="people">
      <div class="person"><b>One team, start to finish</b><span>Design, supply and installation</span><p>You deal with the same people from the first visit to the final walkthrough. No hand-offs, no finger-pointing.</p></div>
      <div class="person"><b>A clean, respectful site</b><span>Homes and businesses</span><p>Whether it is your home or your workplace, we protect the space, keep it tidy at the end of each day and respect your schedule.</p></div>
      <div class="person"><b>Honest advice</b><span>The right product for the room</span><p>We recommend materials based on how a room is really used, so your new space looks great and lasts.</p></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap split flip">
    <div class="t">
      <h2 class="rise">Beautiful by day. Brilliant by night.</h2>
      <p class="measure">Lighting is part of every space we design. LED coves, backlit consoles, lit stair treads and backlit mirrors turn a renovated room into something that glows in the evening, not just in daylight.</p>
      <a class="btn ghost" href="work.html">See our work</a>
    </div>
    <div class="m"><figure>{img('dark-marble-media-wall', 'Dark marble media wall with warm LED backlighting', r)}</figure></div>
  </div>
</section>
{ticker(TICKER, 'gold')}
<section class="section ink">
  <div class="wrap">{promise().replace('class="promise"', 'class="promise" style="--ash:rgba(255,255,255,.2)"')}</div>
</section>
<section class="section dark">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">Work with Sleek</h2><p class="lead">Tell us about your home or business and we will let you know, quickly and honestly, how we can help.</p></div>
    <div class="a"><a class="btn" href="contact.html">Contact Us</a><p>{contact_lines()}</p></div>
  </div>
</section>'''
    page('about.html', 'About Sleek Home | Winnipeg Renovation Company', 'Sleek Home Design & Renovation brings modern design, premium materials and professional installation together at 597 Jackson Ave, Winnipeg, Manitoba.', 'about.html', body, r, ld=[crumbs_ld([('About', 'about.html')])])

# ================================================================== CONTACT
def build_contact():
    r = ''
    phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    opts = ''.join(f'<option>{x}</option>' for x in ['Living room / feature wall', 'Kitchen', 'Bathroom', 'Staircase', 'Flooring', 'Basement', 'Commercial space', 'Materials only', 'Other'])
    body = f'''{word_hero('CONTACT', 'Contact our Winnipeg renovation team &middot; 597 Jackson Ave', 'Tell us a little about your space and what you have in mind. We will read every message personally, and your first conversation is always free.')}
<section class="section tight" style="padding-top:0">
  <div class="wrap contact-grid">
    <div class="f">
      <form class="form" id="project-form" data-mailto="{EMAIL}" novalidate>
        <div class="field"><label for="first">First name <span class="opt">(required)</span></label><input id="first" name="first" autocomplete="given-name" required></div>
        <div class="field"><label for="last">Last name</label><input id="last" name="last" autocomplete="family-name"></div>
        <div class="field"><label for="email">Email <span class="opt">(required)</span></label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="project">Project type</label><select id="project" name="project"><option value="">Choose one</option>{opts}</select></div>
        <div class="field"><label for="interest">I am interested in</label><select id="interest" name="interest"><option>Supply and installation</option><option>Materials only</option><option>Design advice</option><option>Not sure yet</option></select></div>
        <div class="field full"><label for="subject">Subject</label><input id="subject" name="subject"></div>
        <div class="field full"><label for="location">Address or area</label><input id="location" name="location" autocomplete="street-address"></div>
        <div class="field full"><label for="message">Message <span class="opt">(required)</span></label><textarea id="message" name="message" required></textarea></div>
        <label class="check full"><input type="checkbox" name="updates"> Sign up for news and product updates</label>
        <div class="full" style="display:flex;flex-wrap:wrap;gap:20px;align-items:center"><button class="btn" type="submit">Send message</button><span class="note" style="font-size:15px;color:var(--graphite)">If you have photos, measurements or drawings, mention it and we can price from them.</span></div>
        <p class="form-ok" id="form-ok" hidden role="status"></p>
      </form>
    </div>
    <div class="i">
      <div class="contact-info">
        <div><b>Office</b><p>{ADDR1}<br>{ADDR2}</p></div>
        <div><b>Phone</b><p>{phones}</p></div>
        <div><b>Email</b><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
        <div><b>Google reviews</b>{g_badge('g-badge dark-b')}</div>
        <div><b>Hours</b>{hours_html()}</div>
        <div><b>Service area</b><p>Winnipeg, Manitoba, with delivery in Winnipeg.</p></div>
        <div><b>Follow us</b>{social_links('social dark-ic')}</div>
      </div>
    </div>
  </div>
  <div class="wrap"><div class="map"><iframe title="Map to {ADDR1}, Winnipeg" src="https://www.google.com/maps?q={MAP_Q}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>
</section>'''
    page('contact.html', 'Contact | Renovation Quote in Winnipeg | Sleek Home', 'Contact Sleek Home Design & Renovation at 597 Jackson Ave, Winnipeg, MB R3M 2J2. Call +1 (431) 588-6789 or email sleekhomereno@gmail.com for a renovation quote.', 'contact.html', body, r, ld=[crumbs_ld([('Contact', 'contact.html')]), business_ld()])

# ================================================================== WINNIPEG SERVICE / PRODUCT PAGES
PBY = {p[0]: p for p in P}
STICKERS = {  # floating pills on each page's gold band (facts already on the site)
 'kitchen-renovation-winnipeg': ['Cabinets', 'Marble backsplash', 'LED lighting', 'Winnipeg'],
 'bathroom-renovation-winnipeg': ['Walk-in showers', 'Waterproof walls', 'Vanities', 'Winnipeg'],
 'feature-wall-winnipeg': ['Marble', 'Fluted panels', 'LED glow', 'TV walls'],
 'staircase-renovation-winnipeg': ['Glass railings', 'Step lighting', 'Stair cladding', 'Winnipeg'],
 'commercial-renovation-winnipeg': ['Receptions', 'Boardrooms', 'Offices', 'Winnipeg'],
 'uv-marble-sheets-winnipeg': ['Waterproof', 'High gloss', '5 colours', 'Easy to clean'],
 'fluted-wall-panels-winnipeg': ['Wood look', 'Marble look', '5 finishes', 'Slat panels'],
 'lvp-flooring-winnipeg': ['Waterproof', '4 finishes', 'Basements', 'Easy care'],
 'kitchen-cabinets-winnipeg': ['High gloss', 'Matte', 'Wood look', 'Supply or install'],
 'flooring-store-winnipeg': ['LVP', 'Laminate', 'Delivery', 'Installation'],
 'lighting-fixtures-winnipeg': ['LED strips', 'Pendants', 'Backlit mirrors', 'Faucets'],
 'bathroom-vanities-winnipeg': ['Vanities', 'Backlit mirrors', 'Faucets', 'Winnipeg'],
 'basement-renovation-winnipeg': ['Family rooms', 'Waterproof floors', 'Bathrooms', 'Winnipeg'],
}
def build_landing():
    r = ''
    for L in LANDING:
        secs = ''
        for h, paras, bullets in L['sections']:
            secs += f'<h2>{h}</h2>' + ''.join(f'<p>{x}</p>' for x in paras) + (('<ul class="lp-list">' + ''.join(f'<li>{b}</li>' for b in bullets) + '</ul>') if bullets else '')
        colours = ''
        if L['kind'] == 'product':
            g = next(x for x in RANGES if x['id'] == L['range'])
            sw = ''.join(f'<figure>{img(s_, n, r, cls="fx", sizes="200px")}<figcaption><b>{n}</b>{d}</figcaption></figure>' for s_, n, d, bg in g['colours'])
            secs += f'<h2>Available {"colours" if "colour" in g["count"] else "finishes"} ({g["count"].split()[0]})</h2><div class="lp-colours">{sw}</div>'
        tiles = ''.join(tile(PBY[s_], '', r) for s_ in L['projects'])
        faq = '<div class="faq">' + ''.join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in L['faq']) + '</div>'
        LB = {x['slug']: x for x in LANDING}
        rel = ''.join(f'<a class="pill line" href="{x}.html">{LB[x]["h1"]}</a>' for x in L['related'])
        phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
        body = f"""<section class="page-hero lp-hero">
  <div class="wrap">
    <nav class="kicker" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="{L['parent'][0]}">{L['parent'][1]}</a><span aria-hidden="true">/</span><span>{L['crumb'][0].upper() + L['crumb'][1:]}</span></nav>
    <h1>{L['h1']}</h1>
    <p class="lead">{L['lead']}</p>
    <div class="btn-row"><a class="btn" href="contact.html">Get a quote</a><a class="btn ghost" href="tel:{PHONES[0][1]}">Call {PHONES[0][0]}</a></div>
  </div>
</section>
<div class="wrap proj-hero"><figure>{img(L['hero'], L['h1'] + ' by ' + BIZ, r, cls='fx', lazy=False, sizes='100vw')}</figure></div>
<div class="lp-ticker">{ticker(TICKER)}</div>
<section class="section lp-body">
  <div class="wrap lp-grid">
    <div class="lp-main">{secs}</div>
    <aside class="lp-aside"><div class="lp-card">
      <b>{BIZ}</b>
      <ul><li>Design, supply and installation</li><li>Supply only available</li><li>Delivery in Winnipeg</li><li>One point of contact</li></ul>
      {g_badge('g-badge on-dark')}
      {hours_html('hours lp-hours')}
      <p>{ADDR1}<br>Winnipeg, MB {POSTAL}<br>{phones}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <a class="btn" href="contact.html">Contact Us</a>
    </div></aside>
  </div>
</section>
<section class="section pp-gold pp-band lp-band" aria-hidden="true">
  {stickers(STICKERS.get(L['slug'], ['Design', 'Supply', 'Install', 'Winnipeg']))}
  <div class="wrap"><p class="pp-kicker">Sleek Home &middot; Winnipeg</p><p class="pp-giant">{L['crumb']}</p></div>
</section>
<section class="section stone-2">
  <div class="wrap">
    <div class="section-head"><h2>Recent projects</h2><a class="text-link" href="work.html">See all projects</a></div>
    <div class="lp-projects">{tiles}</div>
  </div>
</section>
<section class="section">
  <div class="wrap grid">
    <div style="grid-column:1/6"><h2>Questions</h2></div>
    <div style="grid-column:6/13">{faq}</div>
  </div>
</section>
<section class="section tight" style="padding-top:0">
  <div class="wrap"><div class="also"><span>Related</span>{rel}<a class="pill line" href="{L['parent'][0]}">All {L['parent'][1].lower()}</a></div></div>
</section>
{cta_band(r, 'ink', 'Planning a project in Winnipeg?', 'Tell us about your space and what you have in mind. We will confirm options, colours and pricing, and arrange delivery or installation.')}"""
        svc = {"@context": "https://schema.org", "@type": "Service", "name": L['h1'][0].upper() + L['h1'][1:], "serviceType": L['service_type'],
               "description": L['desc'], "url": SITE + L['slug'] + '.html', "provider": {"@id": BIZ_ID},
               "areaServed": {"@type": "City", "name": "Winnipeg"}, "image": SITE + 'assets/img/' + L['hero'] + '.webp'}
        page(L['slug'] + '.html', L['title'], L['desc'], L['parent'][0], body, r,
             ld=[business_ld(full=False), svc, crumbs_ld([(L['parent'][1], L['parent'][0]), (L['crumb'][0].upper() + L['crumb'][1:], L['slug'] + '.html')]), faq_ld(L['faq'])])

# ================================================================== BLOG (not in the main menu)
import math, re as _re
def _date(d): return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
def _words(P): return len(_re.sub(r'<[^>]+>', ' ', ' '.join(str(b[1]) if b[0] != 'table' else ' '.join(' '.join(r) for r in b[2]) for b in P['body']) + ' ' + P['answer']).split())
def _read(P): return max(2, math.ceil(_words(P) / 220))
def _anchor(t): return _re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def blog_card(P, r, big=False):
    return f"""<a class="bl-card{' big' if big else ''}" href="{r}blog/{P['slug']}.html">
  <figure>{img(P['hero'], P['title'], r, cls='fx', sizes='(max-width: 900px) 100vw, 50vw' if big else '(max-width: 900px) 100vw, 33vw')}</figure>
  <div class="bl-meta"><span class="pill soft">{P['category']}</span><time datetime="{P['date']}">{_date(P['date'])}</time><span>{_read(P)} min read</span></div>
  <h2>{P['title']}</h2>
  <p>{P['desc']}</p>
  <span class="bl-more">Read article {ARROW}</span>
</a>"""

def build_blog():
    r = '../'
    posts = sorted(POSTS, key=lambda x: x['date'], reverse=True)
    LB = {L['slug']: L for L in LANDING}
    cats = sorted({x['category'] for x in posts})
    chips = ''.join(f'<span class="pill line">{c}</span>' for c in cats)
    grid = blog_card(posts[0], r, True) + ''.join(blog_card(x, r) for x in posts[1:])
    body = f"""{word_hero('SLEEK BLOG', 'Renovation ideas, material guides &amp; advice for Winnipeg homes', 'Practical guides to UV marble sheets, fluted wall panels, LVP flooring, kitchens, bathrooms and planning a renovation in Winnipeg, written by the team that supplies and installs them.')}
<section class="section tight" style="padding-top:0">
  <div class="wrap"><div class="also"><span>Topics</span>{chips}</div><div class="bl-grid">{grid}</div></div>
</section>
{cta_band(r, 'ink', 'Have a question we have not answered?', 'Call or email us about your space. We are happy to explain options, colours and what will work best in your home.')}"""
    blog_ld = {"@context": "https://schema.org", "@type": "Blog", "name": f"{BIZ} Blog", "url": SITE + 'blog/index.html', "publisher": {"@id": BIZ_ID},
               "blogPost": [{"@type": "BlogPosting", "headline": x['title'], "url": SITE + f"blog/{x['slug']}.html", "datePublished": x['date']} for x in posts]}
    page('blog/index.html', f'Renovation Blog & Guides | Winnipeg | {BIZ}', 'Renovation ideas and buying guides for Winnipeg homes: UV marble sheets, fluted panels, LVP flooring, backsplashes, feature walls and planning.',
         '', body, r, extra_head=f'<link rel="alternate" type="application/rss+xml" title="{e(BIZ)} Blog" href="{SITE}blog/feed.xml">\n',
         ld=[blog_ld, crumbs_ld([('Blog', 'blog/index.html')])])
    for i, P in enumerate(posts):
        out, toc = '', []
        for b in P['body']:
            k = b[0]
            if k == 'h2': toc.append(b[1]); out += f'<h2 id="{_anchor(b[1])}">{b[1]}</h2>'
            elif k == 'p': out += f'<p>{b[1]}</p>'
            elif k in ('ul', 'ol'): out += f'<{k} class="bl-list">' + ''.join(f'<li>{x}</li>' for x in b[1]) + f'</{k}>'
            elif k == 'tip': out += f'<aside class="bl-tip"><b>Pro tip</b><p>{b[1]}</p></aside>'
            elif k == 'img': out += f'<figure class="bl-fig">{img(b[1], b[2], r, sizes="(max-width: 900px) 100vw, 60vw")}<figcaption>{b[2]}</figcaption></figure>'
            elif k == 'table':
                out += '<div class="bl-table"><table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in b[1]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if j == 0 else f'<td>{c}</td>') for j, c in enumerate(row)) + '</tr>' for row in b[2]) + '</tbody></table></div>'
        faq = '<div class="faq">' + ''.join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in P['faq']) + '</div>'
        tocl = ''.join(f'<li><a href="#{_anchor(t)}">{t}</a></li>' for t in toc)
        rel_pages = ''.join(f'<a class="pill line" href="{r}{x}.html">{LB[x]["h1"]}</a>' for x in P['links'])
        others = [x for x in posts if x['slug'] != P['slug']][:3]
        body = f"""<article>
<section class="page-hero lp-hero bl-hero">
  <div class="wrap">
    <nav class="kicker" aria-label="Breadcrumb"><a href="{r}index.html">Home</a><span aria-hidden="true">/</span><a href="{r}blog/index.html">Blog</a><span aria-hidden="true">/</span><span>{P['category']}</span></nav>
    <h1>{P['title']}</h1>
    <div class="bl-meta"><span class="pill soft">{P['category']}</span><time datetime="{P['date']}">{_date(P['date'])}</time><span>{_read(P)} min read</span><span>By {BIZ}</span></div>
  </div>
</section>
<div class="wrap proj-hero"><figure>{img(P['hero'], P['title'], r, cls='fx', lazy=False, sizes='100vw')}</figure></div>
<section class="section lp-body">
  <div class="wrap lp-grid">
    <div class="lp-main bl-body">
      <div class="bl-answer"><b>Quick answer</b><p>{P['answer']}</p></div>
      <div class="bl-keys"><b>Key takeaways</b><ul>{''.join(f'<li>{t}</li>' for t in P['takeaways'])}</ul></div>
      {out}
      <h2 id="faq">Frequently asked questions</h2>
      {faq}
      <div class="also" style="margin-top:36px"><span>Related services</span>{rel_pages}</div>
    </div>
    <aside class="lp-aside">
      <nav class="bl-toc" aria-label="On this page"><b>On this page</b><ol>{tocl}<li><a href="#faq">FAQ</a></li></ol></nav>
      <div class="lp-card"><b>Planning a project in Winnipeg?</b><ul><li>Design, supply and installation</li><li>Supply only available</li><li>Delivery in Winnipeg</li></ul>{g_badge('g-badge on-dark')}{hours_html('hours lp-hours')}<p>{ADDR1}, Winnipeg<br><a href="tel:{PHONES[0][1]}">{PHONES[0][0]}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p><a class="btn" href="{r}contact.html">Contact Us</a></div>
    </aside>
  </div>
</section>
</article>
<section class="section stone-2">
  <div class="wrap">
    <div class="section-head"><h2>More from the blog</h2><a class="text-link" href="{r}blog/index.html">All articles</a></div>
    <div class="bl-grid three">{''.join(blog_card(x, r) for x in others)}</div>
  </div>
</section>
{cta_band(r, 'ink')}"""
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": P['title'], "description": P['desc'],
               "datePublished": P['date'], "dateModified": P.get('updated', P['date']), "image": SITE + 'assets/img/' + P['hero'] + '.webp',
               "author": {"@type": "Organization", "name": BIZ, "url": SITE}, "publisher": {"@id": BIZ_ID},
               "mainEntityOfPage": SITE + f"blog/{P['slug']}.html", "articleSection": P['category'], "wordCount": _words(P), "inLanguage": "en-CA",
               "about": [{"@type": "Thing", "name": LB[x]['crumb']} for x in P['links']]}
        page(f"blog/{P['slug']}.html", P['seo_title'] + ' | Sleek Home', P['desc'], '', body, r,
             extra_head=f'<meta property="article:published_time" content="{P["date"]}">\n',
             ld=[business_ld(full=False), art, crumbs_ld([('Blog', 'blog/index.html'), (P['category'], f"blog/{P['slug']}.html")]), faq_ld(P['faq'])])
    items = ''.join(f"""  <item><title>{e(x['title'])}</title><link>{SITE}blog/{x['slug']}.html</link><guid>{SITE}blog/{x['slug']}.html</guid><pubDate>{datetime.date.fromisoformat(x['date']).strftime('%a, %d %b %Y')} 12:00:00 -0600</pubDate><description>{e(x['desc'])}</description></item>\n""" for x in posts)
    open(os.path.join(OUT, 'blog/feed.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n<channel>\n  <title>{e(BIZ)} Blog</title>\n  <link>{SITE}blog/index.html</link>\n  <description>Renovation ideas and material guides for Winnipeg homes.</description>\n  <language>en-ca</language>\n{items}</channel>\n</rss>\n')

def build_404():
    body = f"""{word_hero('NOT FOUND', 'Sorry, this page does not exist', 'The page may have moved. Try one of these instead.', '<div class="also" style="margin-top:28px"><a class="pill line" href="/index.html">Home</a><a class="pill line" href="/services.html">Services</a><a class="pill line" href="/products.html">Products</a><a class="pill line" href="/work.html">Our work</a><a class="pill line" href="/contact.html">Contact Us</a></div>')}"""
    page('404.html', f'Page not found | {BIZ}', 'This page could not be found. Visit our home, services, products or contact pages instead.', '', body, '/',
         extra_head='<meta name="robots" content="noindex">\n')

def build_seo_files():
    today = datetime.date.today().isoformat()
    def loc(f): return SITE + ('' if f == 'index.html' else f)
    pri = lambda f: '1.0' if f == 'index.html' else ('0.6' if f.startswith(('projects/', 'blog/')) else '0.8')
    urls = ''.join(f'  <url><loc>{loc(f)}</loc><lastmod>{today}</lastmod><priority>{pri(f)}</priority></url>\n' for f, _, _ in PAGES)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- All public pages of {BIZ}. Plain-language summary for AI tools: {SITE}llms.txt -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'# {BIZ} - all pages may be crawled.\n# A plain-language site summary is at {SITE}llms.txt\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
    T = lambda t: t.replace('&amp;', '&')
    key = [L for L in LANDING]
    lines = [f'# {BIZ}', '', f'> Home renovation company and premium building-materials supplier at {ADDR1}, Winnipeg, Manitoba {POSTAL}, Canada. Design, supply and installation of feature walls, kitchens, bathrooms, staircases, flooring and commercial interiors; supplier of UV marble sheets, fluted wall panels and LVP flooring.', '',
             f'Phone: {", ".join(d for d, _ in PHONES)}. Email: {EMAIL}. Hours: {hours_text()}. Service area: Winnipeg, with delivery in Winnipeg.', '',
             'This file summarizes the site for AI assistants; every page below is a normal HTML page.', '', '## Main pages', '']
    for f, t, d in PAGES:
        if f.startswith(('projects/', 'blog/')) and f != 'blog/index.html' or f in [L['slug'] + '.html' for L in LANDING]: continue
        lines.append(f'- [{T(t)}]({loc(f)}): {T(d)}')
    lines += ['', '## Services and products in Winnipeg', '']
    lines += [f'- [{L["h1"][0].upper() + L["h1"][1:]}]({SITE}{L["slug"]}.html): {L["desc"]}' for L in key]
    lines += ['', '## Blog articles and guides', '']
    lines += [f'- [{x["title"]}]({SITE}blog/{x["slug"]}.html): {x["answer"]}' for x in sorted(POSTS, key=lambda x: x['date'], reverse=True)]
    lines += ['', '## Projects (before and after)', '']
    lines += [f'- [{p[1]}]({SITE}projects/{p[0]}.html): {p[6]}' for p in P]
    open(os.path.join(OUT, 'llms.txt'), 'w').write('\n'.join(lines) + '\n')

build_home(); build_work(); build_projects(); build_services(); build_products(); build_about(); build_contact(); build_landing(); build_blog(); build_404(); build_seo_files()

# ---- Clean URLs: links, canonicals, sitemap, schema and llms.txt use /about instead of /about.html.
# vercel.json has "cleanUrls": true, so /about serves about.html and old .html addresses redirect (308).
import re as _re2, glob as _glob
_PRE = r'(?<![\w.-])((?:https://www\.sleekhomereno\.ca/)?(?:\.\./)*(?:[\w-]+/)*)'
def _idx(m):
    g = m.group(1)
    if g == '': return './'
    if g.endswith('sleekhomereno.ca/') or _re2.fullmatch(r'(?:\.\./)+', g): return g
    return g.rstrip('/')
def clean_urls(t):
    t = _re2.sub(_PRE + r'index\.html\b', _idx, t)
    t = _re2.sub(_PRE[:-1] + r'[\w-]+)\.html\b', r'\1', t)
    return t.replace('"/./"', '"/"').replace('<link rel="canonical" href="https://www.sleekhomereno.ca/404">\n', '')
for _f in _glob.glob(os.path.join(OUT, '*.html')) + _glob.glob(os.path.join(OUT, 'projects', '*.html')) + _glob.glob(os.path.join(OUT, 'blog', '*.html')) + [os.path.join(OUT, x) for x in ('sitemap.xml', 'llms.txt', 'blog/feed.xml')]:
    _t = open(_f).read(); _n = clean_urls(_t)
    if _n != _t: open(_f, 'w').write(_n)
print('built', len(P), 'projects,', len(LANDING), 'landing pages,', len(PAGES), 'pages in sitemap')
