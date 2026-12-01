#!/usr/bin/env python3
"""Generates the static Sleek Home Design & Renovation website."""
import os, html, json

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIZ = 'Sleek Home Design & Renovation'
ADDR1, ADDR2 = '597 Jackson Ave', 'Winnipeg, Manitoba, Canada'
PHONES = [('+1 (431) 588-6789', '+14315886789'), ('+1 (431) 388-9220', '+14313889220'), ('+1 (204) 698-6006', '+12046986006')]
EMAIL = 'sleekhomereno@gmail.com'
MAP_Q = '597+Jackson+Ave,+Winnipeg,+MB,+Canada'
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
  ['Marble-look reception desk front', 'Grey marble feature wall', 'Oak slat accent panels', 'LED platform lighting', 'SPC flooring'],
  'UV marble sheets, wood slat panels, SPC flooring, lighting'),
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
  'UV marble sheets, fluted panels, SPC flooring, lighting'),
 ('office-reception-lounge', 'Office Reception and Lounge', 'Commercial interior', 'commercial', 'office-reception', True,
  'A mid-construction office space completed as a calm reception and lounge, with a marble desk, fluted panels and new flooring.',
  ['Reception desk', 'Marble and fluted wall finishes', 'New flooring', 'Lighting'],
  'UV marble sheets, fluted panels, SPC flooring'),
 ('open-plan-spc-flooring', 'Open-Plan SPC Flooring', 'Flooring', 'stairs', 'basement-spc-flooring', True,
  'A bare, stained concrete floor finished with waterproof grey-oak SPC flooring across an open-plan living and kitchen area.',
  ['Subfloor preparation', 'SPC rigid-core flooring', 'Trims and transitions'],
  'SPC flooring'),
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
 'open-plan-spc-flooring': ['oak-flooring-lounge', 'staircase-grey-floor'],
}

def hero_img(p):
    return f"{p[4]}-after" if p[5] else p[4]

# ------------------------------------------------------------------ layout
NAV = [('work.html', 'Work'), ('services.html', 'Services'), ('products.html', 'Products'), ('about.html', 'About'), ('contact.html', 'Contact')]

def head(title, desc, r, extra=''):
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
<meta property="og:image" content="{r}assets/img/living-room-marble-oak.jpg">
<link rel="icon" href="{r}assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700&family=Sora:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/style.css">
{extra}</head>
'''

def header(active, r):
    links = ''.join(f'<a href="{r}{h}"' + (' aria-current="page"' if h == active else '') + f'>{t}</a>' for h, t in NAV)
    mlinks = ''.join(f'<a href="{r}{h}">{t}</a>' for h, t in NAV)
    phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r}index.html" aria-label="{BIZ} home">
      <img class="logo-dark" src="{r}assets/img/logo-mark-ink.png" alt="" width="1029" height="434">
      <img class="logo-light" src="{r}assets/img/logo-mark-white.png" alt="" width="1029" height="434">
      <span class="wordmark" aria-hidden="true"><b>HOME DESIGN</b><span>&amp; RENOVATION</span></span>
    </a>
    <nav class="nav" aria-label="Primary">
      {links}
      <a class="btn" href="{r}contact.html">Start a project</a>
    </nav>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav"><i></i><i></i><i></i></button>
  </div>
</header>
<nav class="mobile-nav" id="mobile-nav" aria-label="Mobile">
  <a href="{r}index.html">Home</a>{mlinks}
  <div class="meta">
    <p>{ADDR1}, {ADDR2}<br>{phones}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</nav>
'''

def footer(r):
    phones = ''.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    explore = ''.join(f'<a href="{r}{h}">{t}</a>' for h, t in NAV)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="top">
      <div class="mark"><img src="{r}assets/img/logo-white.png" alt="{BIZ}" width="1088" height="593" loading="lazy"><p>Modern home design, renovation solutions and premium construction materials.</p></div>
      <div class="col wide"><b>{BIZ}</b><p>{ADDR1}<br>{ADDR2}</p><a class="gold-link" href="https://www.google.com/maps/search/?api=1&amp;query={MAP_Q}" target="_blank" rel="noopener" style="margin-top:12px">Get directions</a></div>
      <div class="col wide"><b>Contact</b>{phones}<a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="col"><b>Explore</b>{explore}</div>
    </div>
    <div class="bottom"><span>&copy; <span data-year>2026</span> {BIZ}. All rights reserved.</span><span>Winnipeg, Manitoba</span></div>
  </div>
</footer>
<a class="call-fab" href="tel:{PHONES[0][1]}" aria-label="Call {PHONES[0][0]}">{PHONE_I}</a>
<script src="{r}js/main.js"></script>
</body>
</html>
'''

def page(fname, title, desc, active, body, r='', main_cls='main', extra_head=''):
    out = head(title, desc, r, extra_head) + '<body>\n' + header(active, r) + f'<main class="{main_cls}" id="main">\n' + body + '\n</main>\n' + footer(r)
    path = os.path.join(OUT, fname)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(out)

from PIL import Image as _PI
_DIM = {}
def dims(src):
    if src not in _DIM:
        with _PI.open(os.path.join(OUT, 'assets/img', src + '.jpg')) as im: _DIM[src] = im.size
    return _DIM[src]

def img(src, alt, r, cls='fx reveal', w=None, h=None, lazy=True, sizes='(max-width: 900px) 100vw, 50vw'):
    W, H = dims(src)
    mw = min(W, 800)
    srcset = (f'{r}assets/img/m/{src}.jpg {mw}w, ' + (f'{r}assets/img/l/{src}.jpg 1200w, ' if W > 1250 else '') + f'{r}assets/img/{src}.jpg {W}w') if W > 820 else ''
    ss = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ''
    return f'<img class="{cls}" src="{r}assets/img/{src}.jpg"{ss} alt="{e(alt)}" width="{W}" height="{H}"' + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '>'

def contact_lines(r=''):
    phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    return f'{phones}<br><a href="mailto:{EMAIL}">{EMAIL}</a>'

def tile(p, cls, r, extra_attr=''):
    return f'''<a class="tile {cls}" href="{r}projects/{p[0]}.html"{extra_attr}>
  <figure><div class="frame">{img(hero_img(p), p[1] + ', ' + p[2].lower() + ' by ' + BIZ, r)}</div>
  <figcaption><b>{e(p[1])}</b><span>{e(p[2])}</span></figcaption></figure>
</a>'''

def svc_item(href, h, p):
    return f'<li><a href="{href}"><div><h4>{h}</h4><p>{p}</p></div>{ARROW}</a></li>'

def cta_band(r, cls='', title='Tell us about your project', lead='A short conversation is enough to understand your space, your style and your budget. We will tell you honestly what we can do and what it will take.', panel=False):
    pc = 'panel ' if panel else ''
    return f'''<section class="{pc}section {cls}">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">{title}</h2><p class="lead">{lead}</p></div>
    <div class="a">
      <a class="btn" href="{r}contact.html">Start a project</a>
      <p>{contact_lines(r)}<br><span class="muted">{ADDR1}, Winnipeg</span></p>
    </div>
  </div>
</section>'''

PRODUCTS = [
 ('flooring', 'Flooring', 'Laminate, engineered and wood-look floors in warm oaks and modern greys, chosen to suit how each room is used.', 'oak-flooring-lounge'),
 ('uv-marble-sheets', 'UV Marble Sheets', 'High-gloss, marble-look wall sheets for feature walls, backsplashes and bathrooms. Lightweight, waterproof and quick to install.', 'marble-tv-wall'),
 ('spc-flooring', 'SPC Flooring', 'Rigid stone-plastic-composite flooring: 100% waterproof, stable and hard-wearing, ideal for basements, kitchens and busy spaces.', 'basement-spc-flooring-after'),
 ('kitchen-cabinets', 'Kitchen Cabinets', 'Modern cabinetry in high-gloss, matte and wood-look finishes, paired with backsplashes and lighting for a complete kitchen upgrade.', 'kitchen-backsplash-after'),
 ('wall-panels', 'Acoustic and Decorative Wall Panels', 'Fluted, slatted and acoustic wall panels in oak, walnut, grey and charcoal that add warmth, texture and better sound.', 'boardroom-dark-fluted'),
 ('lighting-fixtures', 'Lighting, Electrical and Plumbing Fixtures', 'LED strips, pendants, sconces and backlit mirrors, plus modern switches, faucets, shower systems and vanity fixtures.', 'bathroom-shower-after'),
 ('furnishings', 'Modern Home Furnishings', 'Media consoles, accent furniture and finishing pieces that complete the look of a newly renovated space.', 'living-room-marble-oak'),
]

def product_cards(r, items=PRODUCTS, link=True):
    out = []
    for i, (pid, name, desc, im) in enumerate(items, 1):
        href = f'{r}products.html#{pid}'
        out.append(f'''<a class="product" href="{href}"><figure>{img(im, name + ' from ' + BIZ, r)}</figure><span class="n">{i:02d}</span><h3>{name}</h3><p>{desc}</p></a>''')
    return '<div class="products">' + ''.join(out) + '</div>'

PROMISE = [('truck', 'Delivery in Winnipeg', 'Materials delivered to your home or job site.'),
           ('tools', 'Professional installation', 'Supply only, or supply and installation by our team.'),
           ('gem', 'Quality materials', 'Modern, durable products chosen for real homes.'),
           ('chat', 'Excellent customer service', 'Clear advice from first visit to final walkthrough.')]
def promise():
    return '<ul class="promise">' + ''.join(f'<li>{ICONS[i]}<div><b>{t}</b>{d}</div></li>' for i, t, d in PROMISE) + '</ul>'

REVIEWS = [
 ('Our living room feature wall completely changed the feel of the house. The marble sheets and fluted panels look high-end, and the team kept everything clean and on schedule.', 'Homeowner', 'Living room feature wall'),
 ('They helped us pick the right SPC flooring for our basement and installed it quickly. It looks great and we no longer worry about moisture.', 'Homeowner', 'Basement flooring'),
 ('From the first visit they listened to what we wanted for our kitchen and bathroom, explained the options clearly and delivered exactly what was promised.', 'Homeowner', 'Kitchen and bathroom renovation'),
 ('Our office reception now makes the impression we wanted. Professional, responsive and great attention to detail.', 'Business owner', 'Commercial reception'),
]
def reviews_section(r, panel=True):
    q = ''.join(f'''<figure class="quote"><blockquote><p>{e(t)}</p></blockquote><figcaption><b>{n}</b><span class="ctx">{c}</span><span class="sample">Sample review — replace with a real client review</span></figcaption></figure>''' for t, n, c in REVIEWS)
    pc = 'panel ' if panel else ''
    return f'''<section class="{pc}section" id="reviews">
  <!-- NOTE: the four reviews below are SAMPLE text. Replace them with genuine client reviews (e.g. from Google) before launch. -->
  <div class="wrap">
    <div class="section-head"><h2 class="rise">What clients say</h2><div class="head-aside"><div class="q-nav"><button class="q-btn" type="button" data-dir="-1" aria-label="Previous reviews">{CHEV}</button><button class="q-btn next" type="button" data-dir="1" aria-label="Next reviews">{CHEV}</button></div><a class="text-link" href="{r}contact.html">Share your experience</a></div></div>
    <div class="quotes" tabindex="0" role="group" aria-label="Client reviews, scrollable">{q}</div>
  </div>
</section>'''

# ================================================================== HOME
def build_home():
    r = ''
    byslug = {p[0]: p for p in P}
    home_work = [('black-marble-media-wall', 'a'), ('oak-and-glass-staircase', 'b'), ('grey-marble-bathroom', 'c'), ('grey-marble-reception', 'd')]
    tiles = ''.join(tile(byslug[s], c, r) for s, c in home_work)
    body = f'''<div class="stack">
<section class="hero panel">
  <figure class="hero-media">{img('living-room-marble-oak', 'Bright living room with a white marble feature wall, oak fluted panels and a floating backlit console by ' + BIZ, r, cls='fx', lazy=False, sizes='100vw')}</figure>
  <div class="wrap hero-copy">
    <h1>Modern living. Beautiful spaces.</h1>
    <p class="lead">{BIZ} is your Winnipeg destination for modern home design, renovation solutions and premium construction materials, from flooring and UV marble sheets to kitchen cabinets, wall panels, lighting and fixtures.</p>
    <div class="btn-row"><a class="btn" href="contact.html">Start a project</a><a class="btn ghost" href="work.html">See our work</a></div>
  </div>
</section>
<section class="panel section">
  <div class="wrap grid">
    <div style="grid-column:1/5" class="facts-col">
      <ul class="facts">
        <li><b>Design, supply and installation</b>One team from the first idea to the final fixture. We help you design the space, supply the materials and install them.</li>
        <li><b>Premium materials in one place</b>Flooring, UV marble sheets, SPC flooring, kitchen cabinets, acoustic and decorative wall panels, lighting, electrical and plumbing fixtures, and modern furnishings.</li>
        <li><b>Winnipeg, Manitoba</b>Based at {ADDR1}, with delivery across Winnipeg.</li>
      </ul>
    </div>
    <div style="grid-column:6/13">
      <span class="eyebrow">Our mission</span>
      <p class="lead wide rise">Our mission is to bring quality, affordability, and modern luxury to every space.</p>
      <p class="measure">We specialize in transforming everyday rooms into modern, beautifully finished spaces: marble feature walls, fluted panels, new floors, kitchens, bathrooms and staircases, for homes and businesses alike. Because we supply the materials ourselves, you get premium finishes at fair prices, matched and installed by people who know the products inside out.</p>
      <a class="btn ghost" href="about.html">About Sleek</a>
    </div>
  </div>
</section>
<section class="panel section stone-2" id="services">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Different spaces. Same commitment.</h2><a class="text-link" href="services.html">All services</a></div>
    <div class="svc-groups"><div class="svc-group"><figure>{img('living-dark-marble', 'Living room renovation by ' + BIZ, r)}</figure><h3>For homeowners</h3><p>Living rooms, kitchens, bathrooms, staircases and basements, finished with modern materials by one hands-on team from the first visit to the final walkthrough.</p><ul class="svc-list">{svc_item('services.html#living-rooms', 'Living rooms and feature walls', 'Marble media walls, fluted panels, floating consoles and LED lighting.')}{svc_item('services.html#kitchens-bathrooms', 'Kitchens and bathrooms', 'Cabinets, marble backsplashes, walk-in showers, vanities and fixtures.')}{svc_item('services.html#stairs-flooring', 'Staircases and flooring', 'Stair cladding, glass balustrades, SPC and laminate flooring.')}</ul></div><div class="svc-group"><figure>{img('boardroom-grey-marble', 'Commercial boardroom by ' + BIZ, r)}</figure><h3>For businesses</h3><p>Offices, receptions, boardrooms and corridors that make a strong first impression, planned around people who are still working there.</p><ul class="svc-list">{svc_item('services.html#commercial', 'Commercial interiors', 'Reception desks, feature walls, boardrooms and corridors.')}{svc_item('products.html', 'Supply of premium materials', 'Flooring, panels, marble sheets, cabinets, lighting and fixtures.')}{svc_item('services.html#design-supply-install', 'Design, supply and installation', 'One accountable team for the look, the materials and the build.')}</ul></div></div>
  </div>
</section>
<section class="panel section" id="work">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Selected work</h2><a class="text-link" href="work.html">See all projects</a></div>
    <div class="work">{tiles}</div>
  </div>
</section>
<section class="panel section stone" id="products">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Premium materials, ready for your project</h2><a class="text-link" href="products.html">All products</a></div>
    {product_cards(r, PRODUCTS[:6])}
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
{reviews_section(r)}
<section class="panel section stone-2">
  <div class="wrap split">
    <div class="t">
      <h2 class="rise">Modern living. Beautiful spaces.</h2>
      <p class="measure">{BIZ} brings design, materials and installation together under one roof. We specialize in flooring, UV marble sheets, SPC flooring, kitchen cabinets, acoustic and decorative wall panels, lighting, electrical and plumbing fixtures, and modern home furnishings.</p>
      <p class="lead" style="max-width:26ch">Quality. Affordability. Modern luxury.</p>
      <a class="btn ghost" href="about.html">About Sleek</a>
    </div>
    <div class="m"><figure>{img('living-room-dark-fluted', 'Living room with a white marble wall, charcoal fluted panels and LED lighting', r)}</figure></div>
  </div>
</section>
{cta_band(r, panel=True)}
</div>'''
    ld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": BIZ,
          "description": "Modern home design, renovation solutions and premium construction materials in Winnipeg, Manitoba.",
          "telephone": [t for _, t in PHONES], "email": EMAIL, "image": "assets/img/living-room-marble-oak.jpg", "logo": "assets/img/logo-ink.png",
          "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Winnipeg", "addressRegion": "MB", "addressCountry": "CA"},
          "areaServed": {"@type": "City", "name": "Winnipeg"}, "slogan": "Modern Living. Beautiful Spaces."}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    page('index.html', f'{BIZ} | Modern Renovation & Premium Materials in Winnipeg',
         'Modern home design, renovation and premium materials in Winnipeg: flooring, UV marble sheets, SPC flooring, kitchen cabinets, wall panels, lighting and fixtures.',
         'index.html', body, r, main_cls='main flush', extra_head=extra)

# ================================================================== WORK
def build_work():
    r = ''
    tiles = ''.join(tile(p, f'p{(i % 6) + 1}', r, f' data-cat="{p[3]}"') for i, p in enumerate(P))
    fbtns = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in CATS)
    body = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Selected work</h1>
    <p class="lead">Living rooms, kitchens, bathrooms, staircases, floors and commercial interiors, transformed with the premium materials we supply and install.</p>
    <div class="filters" role="group" aria-label="Filter projects">{fbtns}</div>
  </div>
</section>
<section class="section tight" style="padding-top:0">
  <div class="wrap"><div class="work index">{tiles}</div></div>
</section>
<section class="section stone">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">Planning something similar?</h2><p class="lead">We would rather have a short conversation early than a long one late. Tell us what you are thinking about.</p></div>
    <div class="a"><a class="btn" href="contact.html">Start a project</a></div>
  </div>
</section>'''
    page('work.html', f'Our Work | {BIZ}', 'Before and after renovation projects by Sleek Home Design & Renovation in Winnipeg: feature walls, kitchens, bathrooms, staircases, flooring and commercial interiors.', 'work.html', body, r)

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
    <img class="after" src="{r}assets/img/{p[4]}-after.jpg" srcset="{r}assets/img/m/{p[4]}-after.jpg 800w, {r}assets/img/l/{p[4]}-after.jpg 1200w, {r}assets/img/{p[4]}-after.jpg 1600w" sizes="(max-width: 900px) 100vw, 60vw" alt="{e(p[1])} after renovation" loading="lazy">
    <img class="before" src="{r}assets/img/{p[4]}-before.jpg" srcset="{r}assets/img/m/{p[4]}-before.jpg 800w, {r}assets/img/l/{p[4]}-before.jpg 1200w, {r}assets/img/{p[4]}-before.jpg 1600w" sizes="(max-width: 900px) 100vw, 60vw" alt="{e(p[1])} before renovation" loading="lazy">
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
<div class="wrap proj-hero"><figure>{img(hero_img(p), p[1] + ' by ' + BIZ, r, cls='fx', lazy=False, sizes='100vw')}</figure></div>
<section class="wrap">
  <div class="proj-meta">
    <div class="t"><p class="lead">{e(p[6])}</p></div>
    <div class="d">
      <dl><dt>Project</dt><dd>{e(p[2])}</dd><dt>Materials</dt><dd>{e(p[8])}</dd><dt>Service</dt><dd>Design, supply and installation</dd></dl>
      <h4>Scope of work</h4>
      <ul class="highlights">{scope}</ul>
    </div>
  </div>
  <div class="gallery">{compare}{gimgs}</div>
  <nav class="proj-nav" aria-label="More projects">
    <a href="{prev[0]}.html"><small>Previous project</small><b>{e(prev[1])}</b></a>
    <a class="next" href="{nxt[0]}.html"><small>Next project</small><b>{e(nxt[1])}</b></a>
  </nav>
</section>
{cta_band(r, 'stone', 'Want a space like this?', 'Tell us about your room and we will suggest materials, finishes and a clear price for supply and installation.')}'''
        page(f'projects/{p[0]}.html', f'{p[1]} | {BIZ}', p[6][:155], 'work.html', body, r)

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
   'On floors we install laminate and waterproof SPC flooring across living areas, basements and kitchens, with proper preparation, trims and transitions.'],
  ['Stair tread and riser cladding', 'Glass balustrades and slat screens', 'LED step lighting', 'SPC and laminate flooring', 'Basement and open-plan floors'], 'staircase-glass-after'),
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
 ('What is SPC flooring and where should I use it?', 'SPC (stone plastic composite) flooring has a rigid, waterproof core with a realistic wood or stone surface. It is stable and hard-wearing, which makes it a strong choice for basements, kitchens, bathrooms and busy family areas.'),
 ('Do you work on commercial spaces?', 'Yes. We design and finish receptions, offices, boardrooms and corridors, and plan the work around people who are still using the space.'),
 ('How do we get started?', 'Call or email us, or send the form on our contact page. Tell us about the space and what you have in mind, and we will arrange a conversation and a visit.'),
]
def faq_html():
    return '<div class="faq">' + ''.join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in FAQ) + '</div>'

def build_services():
    r = ''
    blocks = ''
    for i, (sid, t, who, paras, scope, im) in enumerate(SERVICES):
        ps = ''.join(f'<p>{x}</p>' for x in paras)
        sc = ''.join(f'<li>{x}</li>' for x in scope)
        blocks += f'''<div class="svc-detail" id="{sid}">
  <div class="t"><h2>{t}</h2><p class="who">{who}</p></div>
  <div class="d">{ps}<h4>Typical scope</h4><ul>{sc}</ul></div>
  <div class="m"><figure>{img(im, t + ' by ' + BIZ, r)}</figure></div>
</div>'''
    body = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Renovation services for homes and businesses</h1>
    <p class="lead">Whether you are updating one wall or a whole floor, you work with one team that designs, supplies and installs, using premium materials from our own range.</p>
  </div>
</section>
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
    <div class="a"><a class="btn" href="contact.html">Start a project</a><p>{contact_lines()}</p></div>
  </div>
</section>'''
    page('services.html', f'Renovation Services | {BIZ}', 'Feature walls, kitchens, bathrooms, staircases, flooring and commercial interiors in Winnipeg: design, supply and installation by Sleek Home Design & Renovation.', 'services.html', body, r)

# ================================================================== PRODUCTS
def build_products():
    r = ''
    blocks = ''
    details = {
     'flooring': ['Warm oaks, natural tones and modern greys', 'Laminate and wood-look options', 'Trims, transitions and underlay'],
     'uv-marble-sheets': ['White, grey, black and gold-vein marble looks', 'Feature walls, backsplashes and showers', 'High-gloss, waterproof and easy to clean'],
     'spc-flooring': ['100% waterproof rigid core', 'Click-lock installation', 'Ideal for basements, kitchens and bathrooms'],
     'kitchen-cabinets': ['High-gloss, matte and wood-look doors', 'Coordinated backsplashes and handles', 'Under-cabinet LED lighting'],
     'wall-panels': ['Fluted and slatted wood-look panels', 'Acoustic panels for quieter rooms', 'Oak, walnut, grey and charcoal finishes'],
     'lighting-fixtures': ['LED strips, pendants, sconces and backlit mirrors', 'Modern switches and electrical fittings', 'Faucets, shower systems and vanity fixtures'],
     'furnishings': ['Floating media consoles', 'Accent furniture and decor', 'Finishing pieces to complete a room'],
    }
    for pid, name, desc, im in PRODUCTS:
        sc = ''.join(f'<li>{x}</li>' for x in details[pid])
        blocks += f'''<div class="svc-detail" id="{pid}">
  <div class="t"><h2>{name}</h2><p class="who">Supply only, or supply and installation.</p></div>
  <div class="d"><p>{desc}</p><h4>Highlights</h4><ul>{sc}</ul><p style="margin-top:22px"><a href="contact.html">Ask about {name.lower()}</a></p></div>
  <div class="m"><figure>{img(im, name + ' from ' + BIZ, r)}</figure></div>
</div>'''
    chips = ''.join(f'<span>{x}</span>' for x in ['Flooring', 'UV marble sheets', 'SPC flooring', 'Kitchen cabinets', 'Acoustic wall panels', 'Decorative wall panels', 'Lighting', 'Electrical fixtures', 'Plumbing fixtures', 'Home furnishings'])
    body = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Premium materials for modern spaces</h1>
    <p class="lead">Everything you need to finish a room in one place, chosen for quality, durability and modern style, at prices that make sense.</p>
    <div class="chips">{chips}</div>
  </div>
</section>
<section class="section tight" style="padding-top:0">
  <div class="wrap">{product_cards(r)}</div>
</section>
<section class="section dark">
  <div class="wrap">
    <div class="section-head"><h2 class="rise">Why buy from Sleek</h2></div>
    <div class="steps">
      <div class="step"><h3>Delivery in Winnipeg</h3><p>Materials delivered to your home or job site.</p></div>
      <div class="step"><h3>Professional installation</h3><p>Supply only, or let our team install for a flawless finish.</p></div>
      <div class="step"><h3>Quality materials</h3><p>Modern, durable products chosen for real homes and businesses.</p></div>
      <div class="step"><h3>Excellent customer service</h3><p>Honest advice on what will work best in your space.</p></div>
    </div>
  </div>
</section>
<section class="section" style="padding-bottom:0">
  <div class="wrap">{blocks}</div>
</section>
{cta_band(r, 'stone', 'Looking for a specific product?', 'Call or email us with what you need. We will confirm availability, finishes and pricing, and arrange delivery or installation.')}'''
    page('products.html', f'Products & Materials | {BIZ}', 'Flooring, UV marble sheets, SPC flooring, kitchen cabinets, acoustic and decorative wall panels, lighting, electrical and plumbing fixtures in Winnipeg.', 'products.html', body, r)

# ================================================================== ABOUT
def build_about():
    r = ''
    body = f'''<section class="page-hero">
  <div class="wrap">
    <h1>A modern design and renovation company in Winnipeg</h1>
    <p class="lead">{BIZ} is your destination for modern home design, renovation solutions and premium construction materials. We bring design, materials and installation together so every space feels complete.</p>
  </div>
</section>
<section class="section tight" style="padding-top:0">
  <div class="wrap">
    <div class="strip" style="margin-top:0">
      <figure>{img('staircase-marble-after', 'Staircase with grey marble wall and LED step lighting', r)}</figure>
      <figure>{img('reception-grey-marble-after', 'Office reception with grey marble wall and oak slats', r)}</figure>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap grid">
    <div style="grid-column:1/5"><span class="eyebrow">Our mission</span><h2 class="rise">Quality, affordability and modern luxury</h2></div>
    <div style="grid-column:6/13">
      <p class="lead wide">Our mission is to bring quality, affordability, and modern luxury to every space.</p>
      <p class="measure">We specialize in flooring, UV marble sheets, SPC flooring, kitchen cabinets, acoustic and decorative wall panels, lighting, electrical and plumbing fixtures, and modern home furnishings. Because we supply the materials as well as install them, we can offer premium finishes at fair prices, and stand behind the result from the first idea to the final walkthrough.</p>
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
<section class="section ink">
  <div class="wrap">{promise().replace('class="promise"', 'class="promise" style="--ash:rgba(255,255,255,.2)"')}</div>
</section>
<section class="section dark">
  <div class="wrap cta">
    <div class="t"><h2 class="rise">Work with Sleek</h2><p class="lead">Tell us about your home or business and we will let you know, quickly and honestly, how we can help.</p></div>
    <div class="a"><a class="btn" href="contact.html">Start a project</a><p>{contact_lines()}</p></div>
  </div>
</section>'''
    page('about.html', f'About Us | {BIZ}', 'Sleek Home Design & Renovation brings modern design, premium materials and professional installation together in Winnipeg, Manitoba.', 'about.html', body, r)

# ================================================================== CONTACT
def build_contact():
    r = ''
    phones = '<br>'.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)
    opts = ''.join(f'<option>{x}</option>' for x in ['Living room / feature wall', 'Kitchen', 'Bathroom', 'Staircase', 'Flooring', 'Basement', 'Commercial space', 'Materials only', 'Other'])
    body = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Start a project</h1>
    <p class="lead">Tell us a little about your space and what you have in mind. We will read every message personally, and your first conversation is always free.</p>
  </div>
</section>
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
        <div><b>Service area</b><p>Winnipeg, Manitoba, with delivery in Winnipeg.</p></div>
      </div>
    </div>
  </div>
  <div class="wrap"><div class="map"><iframe title="Map to {ADDR1}, Winnipeg" src="https://www.google.com/maps?q={MAP_Q}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>
</section>'''
    page('contact.html', f'Contact | {BIZ}', 'Contact Sleek Home Design & Renovation at 597 Jackson Ave, Winnipeg. Call +1 (431) 588-6789 or email sleekhomereno@gmail.com.', 'contact.html', body, r)

build_home(); build_work(); build_projects(); build_services(); build_products(); build_about(); build_contact()
print('built', len(P), 'projects')
