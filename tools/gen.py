import os, json, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
I_PHONE = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
I_TEXT = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'
ARROW = '<svg class="ar" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
NOWRAP = f'<span class="nw">{PHONE}</span>'

CON = {
 1: dict(name='Editorial', tone='Dark', blurb='Oversized type, rounded photo cards, pill tags and a moving ticker. An agency-style layout.',
         h1='Sewer backing up? We pick up. 24/7.',
         sub='A family-owned sewer, water line and drain crew from Snohomish. We bring our own excavators and vac truck.'),
 2: dict(name='Plain and local', tone='Light', blurb='Clean white pages, layered photos, a scroll timeline, stacking equipment cards and a full-screen phone menu.',
         h1='Sewer, Water Line and Drain Repair in Snohomish County',
         sub='Sewage backing up, a leaking water line or a drain that won’t clear. We fix it with our own excavators and vac truck, and we’re open 24/7.'),
 3: dict(name='Pipeline', tone='Dark', blurb='A green pipe runs down every page and branches into each section.',
         h1='Sewer or water line trouble? We’re up 24/7.',
         sub='Family-owned sewer, water line and drain repair in Snohomish County, with our own excavators and vac truck.'),
}

NAV = [('services.html', 'Services', [('services.html', 'All services')] + [(x['slug'] + '.html', x['name']) for x in SERVICES]),
       ('underground.html', 'Underground', [('underground.html', 'Overview')] + [(u['slug'] + '.html', u['name']) for u in UG] + [('underground-projects.html', 'Projects')]),
       ('areas.html', 'Service areas', [('areas.html', 'All service areas')] + [(c['slug'] + '.html', c['name']) for c in CITIES]),
       ('about.html', 'About', None), ('contact.html', 'Contact', None)]
UG_TODO = '<!-- TODO: confirm with Brandon whether Underground pages use 425-559-8886 -->'

PAGES = [('index.html', 'Home'), ('services.html', 'Services')] + [(s['slug'] + '.html', s['short']) for s in SERVICES] + \
        [('underground.html', 'Underground')] + [(u['slug'] + '.html', 'Underground: ' + u['short']) for u in UG] + [('underground-projects.html', 'Underground: Projects')] + \
        [('areas.html', 'Service areas')] + [(c['slug'] + '.html', c['name']) for c in CITIES] + \
        [('about.html', 'About'), ('contact.html', 'Contact'), ('financing.html', 'Financing'), ('blog.html', 'Blog')] + \
        [(p['slug'] + '.html', 'Post: ' + p['title'][:28] + '…') for p in POSTS]


def call_btn(cls='pri', label=None): return f'<a class="btn {cls}" href="{TEL}">{I_PHONE}<span>{label or "Call " + PHONE}</span></a>'
def text_btn(cls='alt'): return f'<a class="btn {cls}" href="{SMS}">{I_TEXT}<span>Text us</span></a>'
def btns(extra=''): return f'<div class="btns">{call_btn()}{text_btn()}{extra}</div>'
def esc(s): return s.replace('&', '&amp;').replace('"', '&quot;')


class Page:
    """Builds the pages for one concept."""
    def __init__(self, n):
        self.n = n; self.c = CON[n]; self.k = 0

    # ---------- section helpers ----------
    def sh(self, title, intro=None, more=None, label=None):
        self.k += 1
        lbl = (f'<span class="lbl">{label}</span>' if self.n == 2 else f'<span class="lbl">({self.k:02d}) {label or ""}</span>') if label else ''
        m = f'<a class="more" href="{more[0]}">{more[1]} {ARROW}</a>' if more else ''
        i = f'<p class="intro">{intro}</p>' if intro else ''
        return f'<div class="sh rv">{lbl}<h2>{title}</h2>{i}{m}</div>'

    def sec(self, inner, cls='', id=None):
        ida = f' id="{id}"' if id else ''
        return f'<section class="sec {cls}"{ida}><i class="tee" aria-hidden="true"></i><div class="wrap">{inner}</div></section>\n'

    # ---------- chrome ----------
    def head(self, title, desc, schema=None):
        sc = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ''
        return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{esc(desc)}">
<meta name="claude:search" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Inter:wght@400;500;600;700&family=Inter+Tight:wght@500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="../css/base.css"><link rel="stylesheet" href="../css/c{self.n}.css">
<script>document.documentElement.classList.add('js')</script>{sc}
</head>'''

    def header(self, cur):
        cur_a = lambda h: ' aria-current="page"' if h == cur else ''
        links, mob = '', ''
        for h, t, kids in NAV:
            on = h == cur or any(k == cur for k, _ in (kids or []))
            if kids:
                sub = ''.join(f'<a href="{k}"{cur_a(k)}>{kt}</a>' for k, kt in kids)
                links += f'<div class="nv{" on" if on else ""}"><a class="nt" href="{h}"{cur_a(h)}>{t}</a><div class="sub"><div class="subin">{sub}</div></div></div>'
                mob += f'<details class="mg"{" open" if on else ""}><summary>{t}</summary><div class="mgl">{sub}</div></details>'
            else:
                links += f'<a href="{h}"{cur_a(h)}>{t}</a>'
                mob += f'<a href="{h}"{cur_a(h)}>{t}</a>'
        mob += '<a href="blog.html">Blog</a>'
        return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="logo" href="index.html"><img src="../img/{'logo-dark.png' if self.n == 2 else 'logo.png'}" alt="Limitless Plumbing and Sewer home" width="146" height="60"></a>
<nav class="nav" aria-label="Main">{links}</nav>
{call_btn('pri hcall', PHONE)}
<details class="menu"><summary aria-label="Menu"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary>
<div class="drop">{mob}<a class="dcall" href="{TEL}">Call {PHONE} · Open 24/7</a></div></details>
</div></header>
'''

    def footer(self):
        sv = ''.join(f'<li><a href="{s["slug"]}.html">{s["short"]}</a></li>' for s in SERVICES) + '<li><a href="underground.html">Excavation and drainage</a></li>'
        ct = ''.join(f'<li><a href="{c["slug"]}.html">{c["name"]}</a></li>' for c in CITIES) + '<li><a href="areas.html">All service areas</a></li>'
        return f'''<footer class="foot"><div class="wrap">
<div class="fcols">
<div class="fb"><a class="logo" href="index.html"><img src="../img/logo.png" alt="Limitless Plumbing and Sewer" width="156" height="64" loading="lazy"></a>
<a class="ftel" href="{TEL}">{PHONE}</a><p>Open 24/7, every day</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>402 Pearl St, Snohomish, WA 98290</p></div>
<div><h3>Services</h3><ul>{sv}</ul></div>
<div><h3>Service areas</h3><ul>{ct}</ul></div>
<div><h3>Company</h3><ul><li><a href="about.html">About</a></li><li><a href="blog.html">Blog</a></li><li><a href="financing.html">Financing</a></li><li><a href="contact.html">Contact</a></li></ul></div>
</div>
<div class="legal"><span>© {YEAR} {NAME}. Licensed and insured. WA license #{LICENSE}.</span><span>Excavation and drainage by <a href="underground.html">Limitless Underground Solutions</a>.</span></div>
</div></footer>
<div class="callbar">{call_btn('pri', 'Call')}{text_btn('alt')}</div>
'''

    def scta(self):
        if self.n != 2: return ''
        return f'<div class="scta" aria-label="Call or text us"><span class="sl"><i class="dot" aria-hidden="true"></i>Open 24/7</span>{call_btn("pri", "Call " + PHONE)}{text_btn("alt")}</div>\n'

    def flip(self, cur):
        names = [p for p, _ in PAGES]; i = names.index(cur)
        prv, nxt = names[i - 1], names[(i + 1) % len(names)]
        chips = '<a class="chip all" href="../index.html" title="All concepts">All</a>' + ''.join(
            f'<a class="chip{" on" if k == self.n else ""}" href="../c{k}/{cur}" title="Concept {k}: {CON[k]["name"]}">{k}</a>' for k in CON)
        opts = ''.join(f'<option value="{p}"{" selected" if p == cur else ""}>{t}</option>' for p, t in PAGES)
        return f'''<nav class="flip" aria-label="Concept pages">{chips}<span class="sep"></span><a href="{prv}" aria-label="Previous page">‹</a>
<select aria-label="Jump to a page" data-jump>{opts}</select><a href="{nxt}" aria-label="Next page">›</a></nav>'''

    def write(self, fname, title, desc, body, schema=None, bodycls='', todo=''):
        self.k = 0
        html = self.head(title, desc, schema) + f'\n<body class="c{self.n} {bodycls}">\n' + (todo + '\n' if todo else '') + self.header(fname) + \
            f'<main id="main">\n{body}</main>\n' + self.footer() + self.scta() + self.flip(fname) + '\n<script src="../js/site.js"></script>\n</body></html>\n'
        d = os.path.join(OUT, f'c{self.n}'); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, fname), 'w').write(html)

    # ---------- shared blocks ----------
    def trust(self):
        return '<section class="trust" aria-label="Why people call us"><ul class="wrap">' + ''.join(f'<li>{t}</li>' for t in TRUST) + '</ul></section>\n'

    def marquee(self):
        if self.n != 1: return ''
        items = ''.join(f'<span>{s["short"]}</span><i aria-hidden="true">✦</i>' for s in SERVICES) + '<span>Excavation and drainage</span><i aria-hidden="true">✦</i><span>Open 24/7</span><i aria-hidden="true">✦</i>'
        return f'<div class="marq" aria-hidden="true"><div class="mq">{items}{items}</div></div>\n'

    def picker(self):
        tabs, panels = '', ''
        for i, (lab, h, means, todo, slug) in enumerate(PICKER):
            sel = 'true' if i == 0 else 'false'
            tabs += f'<button role="tab" id="pt{i}" aria-controls="pp{i}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}"><span>{lab}</span>{ARROW}</button>'
            hid = '' if i == 0 else ' hidden'
            panels += f'''<div class="pp" role="tabpanel" id="pp{i}" aria-labelledby="pt{i}"{hid}><h3>{h}</h3>
<dl><dt>What it usually means</dt><dd>{means}</dd><dt>What to do now</dt><dd>{todo}</dd></dl>
<div class="btns">{call_btn()}<a class="btn alt" href="{slug}.html"><span>{SHORT[slug]}</span>{ARROW}</a></div></div>'''
        return f'<div class="picker rv"><div class="tabs" role="tablist" aria-label="Pick what you’re seeing">{tabs}</div><div class="panels">{panels}</div></div>'

    def counts(self):
        return '<ul class="counts">' + ''.join(f'<li class="rv" style="--d:{i}"><b data-count="{n}">{n}</b><span>{l}</span></li>' for i, (n, l) in enumerate(FLEET)) + '</ul>'

    HOWPOOL = [('brandon-trench.jpg', 'Limitless crew working in a sewer line trench'), ('trench-pipe.jpg', 'New green sewer pipe laid in a trench'),
               ('sewer-dig.jpg', 'Sewer line dig in progress'), ('ug-pipe-crew.jpg', 'Crew setting a cleanout in an open trench'), ('ug-compact-crew.jpg', 'Crew backfilling a trench')]

    def howimg(self, avoid, i):
        pool = [x for x in self.HOWPOOL if x[0] != avoid]
        return pool[i % len(pool)]

    def steps(self, items=STEPS, img='brandon-trench.jpg', alt='Limitless crew working in a sewer line trench'):
        ol = '<ol class="steps">' + ''.join(f'<li class="rv" style="--d:{i}"><i>{i + 1}</i><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items)) + '</ol>'
        return ol

    def reviews(self):
        figs = ''.join(f'<figure class="rev rv" style="--d:{i}"><blockquote>“{q}”</blockquote><figcaption><b>{w}</b>{" · " + j if j else ""}</figcaption></figure>' for i, (q, w, j) in enumerate(REVIEWS))
        return f'<div class="revs">{figs}</div>'

    def post_cards(self, posts=POSTS):
        return '<div class="cards posts">' + ''.join(f'''<a class="card pc rv" style="--d:{i}" href="{p["slug"]}.html"><span class="pim"><img src="../img/{p["img"]}" alt="" loading="lazy"></span>
<span class="in"><span class="meta">{p["date"]} · {p["read"]}</span><span class="t">{p["title"]}</span><span class="go">Read {ARROW}</span></span></a>''' for i, p in enumerate(posts)) + '</div>'

    def service_cards(self, slugs=None, ug=True):
        out = ''
        for i, s in enumerate(SERVICES):
            if slugs and s['slug'] not in slugs: continue
            out += f'<a class="card sc rv" style="--d:{i % 3}" href="{s["slug"]}.html"><span class="t">{s["name"]}</span><span class="p">{s["card"]}</span><span class="go">See how we fix it {ARROW}</span></a>'
        if ug:
            out += f'<a class="card sc rv ug" style="--d:2" href="underground.html"><span class="k">{UG_LABEL}</span><span class="t">Excavation and drainage</span><span class="p">Digging, yard drainage, hydro vac and land clearing with our own machines.</span><span class="go">See Underground {ARROW}</span></a>'
        return f'<div class="cards svc">{out}</div>'

    def ug_cards(self, exclude=None):
        out = ''
        for i, u in enumerate(UG):
            if u['slug'] == exclude: continue
            out += f'<a class="card sc rv" style="--d:{i % 3}" href="{u["slug"]}.html"><span class="t">{u["name"]}</span><span class="p">{u["card"]}</span><span class="go">Learn more {ARROW}</span></a>'
        if exclude != 'underground-projects':
            out += f'<a class="card sc rv ug" style="--d:1" href="underground-projects.html"><span class="t">Projects</span><span class="p">Photos from real jobs: trenches, drains, clearing and site work.</span><span class="go">See the photos {ARROW}</span></a>'
        return f'<div class="cards svc">{out}</div>'

    def gallery(self, items, lb=True):
        figs = ''.join(f'<figure class="gi rv" style="--d:{i % 4}"><a href="../img/{f}" data-lb><img src="../img/{f}" alt="{c}" loading="lazy"></a><figcaption>{c}</figcaption></figure>' for i, (f, c) in enumerate(items))
        return f'<div class="gallery">{figs}</div>'

    def city_chips(self, exclude=None):
        li = ''.join(f'<li><a href="{c["slug"]}.html"{" class=home" if c.get("home") else ""}>{c["name"]}{"<small>Home base</small>" if c.get("home") else ""}</a></li>' for c in CITIES if c['slug'] != exclude)
        li += ''.join(f'<li><span>{n}</span></li>' for n in OTHER_CITIES)
        return f'<ul class="chips">{li}</ul>'

    def map_svg(self, hi=None, w=560, h=440):
        lons = [v[0] for v in GEO.values()]; lats = [v[1] for v in GEO.values()]
        x0, x1, y0, y1 = min(lons) - .05, max(lons) + .05, min(lats) - .04, max(lats) + .04
        P = lambda lo, la: (round((lo - x0) / (x1 - x0) * w), round((y1 - la) / (y1 - y0) * h))
        hx, hy = P(*GEO['Snohomish'])
        g = f'<circle cx="{hx}" cy="{hy}" r="70" class="halo"/>'
        built = {c['name']: c['slug'] for c in CITIES}
        for name, (lo, la) in GEO.items():
            x, y = P(lo, la); home = name == 'Snohomish'; on = hi == name
            cls = 'pt home' if home else ('pt on' if on else ('pt b' if name in built else 'pt'))
            g += f'<line x1="{hx}" y1="{hy}" x2="{x}" y2="{y}" class="ln"/>' if not home else ''
            lab = name + (' · shop' if home else '')
            anchor = 'end' if x > w * .8 else 'start'; dx = -12 if anchor == 'end' else 12
            dot = f'<circle cx="{x}" cy="{y}" r="{9 if home else 6}" class="{cls}"/><text x="{x + dx}" y="{y + 5}" text-anchor="{anchor}" class="{"tl on" if (home or on) else "tl"}">{lab}</text>'
            g += f'<a href="{built[name]}.html">{dot}</a>' if name in built else dot
        return f'<figure class="map"><svg viewBox="-20 -20 {w + 40} {h + 40}" role="img" aria-label="Map of service areas around Snohomish">{g}</svg></figure>'

    def contact(self, title=None):
        t = title or f'Call {NOWRAP}, any time.'
        return f'''<section class="sec contact" id="call"><i class="elbow" aria-hidden="true"></i><div class="wrap ct">
<div class="ct-l rv"><h2>{t}</h2><p class="intro">Or text us, or send the form. It comes straight to us, day or night.</p>
{btns()}<ul class="facts"><li>Open 24/7</li><li>402 Pearl St, Snohomish</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
{self.form()}

</div></section>
'''

    def form(self, title='Send us the details', cls='form rv'):
        return f'''<form class="{cls}" data-form><h3>{title}</h3>
<label>Name<input name="name" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Email<input name="email" type="email" autocomplete="email"></label>
<label>Address or city<input name="address" autocomplete="street-address"></label>
<label class="full">What’s going on?<textarea name="details" rows="3" placeholder="Example: sewage backing up in the basement floor drain"></textarea></label>
<button class="btn pri full" type="submit"><span>Send</span>{ARROW}</button><p class="sent full" role="status"></p></form>'''

    def phero(self, h1, sub, img, alt, crumbs, extra='', kick=''):
        cr = ' <span aria-hidden="true">/</span> '.join(f'<a href="{h}">{t}</a>' if h else f'<span>{t}</span>' for h, t in crumbs)
        return f'''<section class="phero"><i class="pdrop" aria-hidden="true"></i><div class="wrap">
<div class="pt rv"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>{f'<p class="kick">{kick}</p>' if kick else ''}<h1>{h1}</h1><p class="lead">{sub}</p>{btns()}{extra}</div>
<div class="ph rv" style="--d:1"><img src="../img/{img}" alt="{alt}"></div></div></section>
'''

    def line(self, body):
        """Concept 4 wraps the middle of the page in the pipe."""
        return f'<div class="line4">\n{body}</div>\n'

    # ---------- homepage heroes ----------
    def hero(self):
        c = self.c
        if self.n == 1:
            return f'''<section class="hero"><div class="hbox">
<img src="../img/p-excavator-waterfront.jpg" alt="Limitless excavator at a street sewer job above the water" fetchpriority="high">
<div class="hin"><h1 class="rv">{c["h1"]}</h1><p class="lead rv" style="--d:1">{c["sub"]}</p><div class="rv" style="--d:2">{btns()}</div></div>
</div></section>
'''
        if self.n == 2:
            items = [(x['slug'] + '.html', x['short'], x['name'], x['card']) for x in SERVICES] + \
                [('underground.html', 'Excavation and drainage', 'Limitless Underground Solutions', 'Yard drainage, excavation, hydro vac and land clearing with our own machines.')]
            pills = ''.join(f'''<li><a href="{h}"><span class="pn">{sh}</span><span class="pop" aria-hidden="true"><b>{nm}</b><span>{cd}</span><span class="go">See how we fix it {ARROW}</span></span></a></li>''' for h, sh, nm, cd in items)
            return f'''<section class="hero"><div class="wrap hgrid">
<div class="htext"><h1 class="rv">{c["h1"]}</h1><p class="lead rv" style="--d:1">{c["sub"]}</p><div class="rv" style="--d:2">{btns()}</div></div>
<div class="hform rv" style="--d:1">{self.form('Tell us what’s going on', 'form')}</div></div>
<div class="wrap"><nav class="hsv rv" style="--d:3" aria-label="Services"><ul>{pills}</ul></nav></div></section>
'''
        return f'''<section class="hero"><img src="../img/p-crew-waterfront.jpg" alt="Limitless crew, service truck and vac truck at a street job" fetchpriority="high"><i class="pdrop" aria-hidden="true"></i><div class="wrap">
<h1 class="rv">{c["h1"]}</h1><p class="lead rv" style="--d:1">{c["sub"]}</p><div class="rv" style="--d:2">{btns()}</div></div></section>
'''

    # ---------- pages ----------
    def home(self):
        schema = {"@context": "https://schema.org", "@type": "Plumber", "name": NAME, "telephone": "+1-425-870-2946", "email": EMAIL,
                  "address": {"@type": "PostalAddress", "streetAddress": "402 Pearl St", "addressLocality": "Snohomish", "addressRegion": "WA", "postalCode": "98290"},
                  "openingHours": "Mo-Su 00:00-23:59", "foundingDate": "2017",
                  "areaServed": [c['name'] + ', WA' for c in CITIES] + [n + ', WA' for n in OTHER_CITIES]}
        eq_photos = '<div class="eqph"><div class="ph rv"><img src="../img/p-two-excavators.jpg" alt="Two Limitless excavators at a finished driveway" loading="lazy"></div><div class="ph rv" style="--d:1"><img src="../img/p-fleet-trucks.jpg" alt="Limitless service truck and vac truck at a job" loading="lazy"></div></div>'
        if self.n == 2:
            cards = [('3', 'Excavators', 'Mini excavators for tight yards and full-size machines for deep sewer and water line digs.', 'p-two-excavators.jpg', 'Two Limitless excavators at a finished driveway'),
                     ('1', 'Vac truck', 'Hydro vac digs safely around buried gas, power and water lines, then hauls the spoils away.', 'p-hydro-vac.jpg', 'Limitless hydro vac truck at a dig'),
                     ('6', 'Service and dump trucks', 'Four service trucks carry the gear. Two dump trucks haul dirt and debris off your property.', 'p-fleet-sunset.jpg', 'The Limitless fleet lined up at the yard at sunset')]
            eq = self.sh('We own the machines.', (None if self.n == 2 else 'We never wait on a rental yard to start your job.'), None, 'Equipment') + '<div class="stk">' + ''.join(
                f'<article class="sk" style="--i:{i}"><div class="skt"><b data-count="{n}">{n}</b><h3>{t}</h3><p>{d}</p></div><div class="skp"><img src="../img/{img}" alt="{alt}" loading="lazy"></div></article>'
                for i, (n, t, d, img, alt) in enumerate(cards)) + '</div>'
        else:
            eq = self.sh('We own the machines.', 'Three excavators, a vac truck and our own trucks. We never wait on a rental yard to start your job.', None, 'Equipment') + self.counts() + eq_photos
        mid = ('' if self.n == 2 else self.trust()) + \
            self.sec(self.sh('What’s going on?', (None if self.n == 2 else 'Pick the one that sounds like your place.'), ('services.html', 'All services'), 'Start here') + self.picker(), 'pick') + \
            self.sec(eq, 'eq') + \
            self.sec(self.sh('How it works', None, None, 'Process') + self.steps(), 'how') + \
            self.sec(f'''<div class="bran"><div class="ph rv"><img src="../img/brandon.jpg" alt="Brandon, who started Limitless Plumbing and Sewer" loading="lazy"></div>
<div class="rv" style="--d:1">{self.sh("Family-owned since 2017.", None, None, "About us")}<p class="lead">Limitless started in 2017 in Snohomish, and we’re still a family-owned crew. Our team answers the phone day or night, and the same people who pick up are the ones who show up to do the work.</p>
<a class="more" href="about.html">About us {ARROW}</a></div></div>''', 'owner') + \
            self.sec(self.sh('What customers say', None, None, 'Reviews') + self.reviews(), 'reviews') + \
            self.sec(self.sh('From the blog', (None if self.n == 2 else 'Short answers to what people ask us on the phone.'), ('blog.html', 'All posts'), 'Blog') + self.post_cards(), 'blog') + \
            self.sec(self.sh('Where we work', (None if self.n == 2 else 'Out of our shop at 402 Pearl St, Snohomish. All of Snohomish County and north King County.'), ('areas.html', 'Service areas'), 'Areas') + self.city_chips(), 'areas')
        if self.n == 3: mid = self.line(mid)
        body = self.hero() + self.marquee() + mid + self.contact()
        self.write('index.html', 'Sewer, Water Line and Drain Repair in Snohomish, WA | Limitless Plumbing and Sewer',
                   'Family-owned sewer line, water line and drain repair in Snohomish County. Open 24/7, our team answers. Call (425) 870-2946.', body, schema, 'home')

    def services(self):
        body = self.phero('Sewer, Water Line and Drain Services', 'Start with what you’re seeing. Each page says what it usually means and how we fix it.',
                          'p-sewer-job-alley.jpg', 'Limitless service truck and excavator at a sewer job', [('index.html', 'Home'), (None, 'Services')])
        mid = self.sec(self.sh('Pick a service', None, None, 'Services') + self.service_cards(), 'svcs') + \
            self.sec(self.sh('Not sure what it is?', 'Call and describe it. We’ll tell you what it sounds like and come take a look.') + btns(), 'unsure')
        if self.n == 3: mid = self.line(mid)
        self.write('services.html', 'Sewer, Water Line and Drain Services in Snohomish County | Limitless Plumbing and Sewer',
                   'Sewer line repair, water line replacement, drain clearing and hydro jetting, septic repair, and excavation and drainage through Limitless Underground Solutions. Open 24/7.',
                   body + self.marquee() + mid + self.contact(), bodycls='inner')

    def service(self, s):
        signs = ''.join(f'<li>{x}</li>' for x in s['signs'])
        faq = ''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in s['faq'])
        p = PT[s['post']]
        rel = [x for x in SERVICES if x['slug'] != s['slug']][:3]
        relh = ''.join(f'<li><a href="{x["slug"]}.html">{x["name"]} {ARROW}</a></li>' for x in rel)
        body = self.phero(s['h1'], s['sub'], s['img'], s['alt'], [('index.html', 'Home'), ('services.html', 'Services'), (None, s['name'])])
        mid = self.sec(f'''<div class="two"><div>{self.sh("Signs to watch for", None, None, "Signs")}<ul class="ticks rv">{signs}</ul></div>
<aside class="now rv" style="--d:1"><h3>Seeing this right now?</h3><p>Call any time. We pick up 24/7.</p>{call_btn()}</aside></div>''', 'signs') + \
            self.sec(self.sh('How we fix it', 'Camera first, so nobody guesses.', None, 'Process') + self.steps(s['fix'], *self.howimg(s['img'], SERVICES.index(s) + 1)), 'how') + \
            self.sec(f'<div class="two"><div>{self.sh("Questions", None, None, "FAQ")}<div class="faq">{faq}</div></div>' +
                     f'<div class="side rv"><div class="mini">{self.counts()}</div><p>We own every machine we bring.</p><p class="fin">Financing is available through Housecall Pro. <a href="financing.html">How it works</a></p></div></div>', 'faqs') + \
            self.sec(self.sh('Read more', None, None, 'Related') + f'<div class="rel">{self.post_cards([p])}<ul class="rlinks rv">{relh}</ul></div>', 'related')
        if self.n == 3: mid = self.line(mid)
        self.write(s['slug'] + '.html', s['title'] + ' | Limitless Plumbing and Sewer',
                   s['sub'][:150], body + mid + self.contact(), bodycls='inner svcp')

    def city(self, c):
        others = [x for x in CITIES if x['slug'] != c['slug']]
        near = ''.join(f'<li><a href="{x["slug"]}.html">{x["name"]}</a></li>' for x in others)
        h1 = f'Sewer, Water Line and Drain Repair in {c["name"]}, WA'
        sub = f'{c["dist"]} Open 24/7 for sewer backups, water line leaks and clogged drains in {c["name"]}.'
        img = {'snohomish': 'p-excavator-trailer.jpg', 'monroe': 'p-front-yard-trench.jpg', 'everett': 'p-waterfront-barricades.jpg', 'lynnwood': 'p-dump-truck.jpg'}[c['slug']]
        body = self.phero(h1, sub, img, f'Limitless crew on a job near {c["name"]}', [('index.html', 'Home'), ('areas.html', 'Service areas'), (None, c['name'])])
        mid = self.sec(self.sh(f'What we do in {c["name"]}', None, None, 'Services') + self.service_cards(), 'svcs') + \
            self.sec(f'<div class="two"><div class="rv">{self.sh("Local to " + c["name"], None, None, "Local")}<p class="lead">{c["local"]}</p></div>{self.map_svg(c["name"])}</div>', 'local') + \
            self.sec(self.sh('What customers say', None, None, 'Reviews') + self.reviews(), 'reviews') + \
            self.sec(self.sh('Nearby', None, ('areas.html', 'All service areas'), 'Nearby') + f'<ul class="chips">{near}</ul>', 'near')
        if self.n == 3: mid = self.line(mid)
        self.write(c['slug'] + '.html', f'Sewer and Drain Repair in {c["name"]}, WA | Limitless Plumbing and Sewer',
                   f'Sewer line repair, water line replacement and drain clearing in {c["name"]}, WA. Open 24/7. Call (425) 870-2946.',
                   body + mid + self.contact(f'Call {NOWRAP}, any time.'), bodycls='inner cityp')

    def areas(self):
        body = self.phero('Service Areas in Snohomish County and North King County', 'Our shop is at 402 Pearl St in Snohomish. We’re open 24/7 everywhere we work.',
                          'p-aerial-overview.jpg', 'Drone view of a Limitless water line job', [('index.html', 'Home'), (None, 'Service areas')])
        mid = self.sec(f'<div class="two"><div>{self.sh("Where we work", None, None, "Areas")}{self.city_chips()}</div>{self.map_svg()}</div>', 'local')
        if self.n == 3: mid = self.line(mid)
        self.write('areas.html', 'Service Areas: Snohomish, Monroe, Everett, Lynnwood | Limitless Plumbing and Sewer',
                   'Sewer, water line and drain repair across Snohomish County and north King County, from our shop in Snohomish.', body + mid + self.contact(), bodycls='inner')

    def about(self):
        body = self.phero('About Limitless Plumbing and Sewer', 'A family-owned sewer, water line and drain crew from Snohomish. The owner answers the phone.',
                          'brandon.jpg', 'Brandon, owner of Limitless Plumbing and Sewer', [('index.html', 'Home'), (None, 'About')])
        facts = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in [('2017', 'Started Limitless'), ('24/7', 'Brandon answers'), ('Family', 'Owned and run'), (f'#{LICENSE}', 'WA license, insured')])
        mid = self.sec(f'''<div class="two"><div class="story rv">{self.sh("My name is Brandon.", None, None, "Story")}
<p>I’ve lived in Snohomish County my whole life. I worked as a plumber for 7 years, then started Limitless in 2017.</p>
<p>We’re family-owned. I answer the phone day or night, and I’m out on most jobs. I take care of your home as I would my own.</p>
<p>We bought our own excavators and vac truck so we don’t wait on anyone. When you call, we can get moving.</p>
<p><a href="underground.html">Limitless Underground Solutions</a> is our excavation and drainage side. Same crew, same phone number.</p></div>
<ul class="facts2 rv" style="--d:1">{facts}</ul></div>''', 'story') + \
            self.sec(self.sh('Our equipment', 'We own it, we run it, we maintain it.', None, 'Equipment') + self.counts() +
                     '<div class="gal"><div class="ph rv"><img src="../img/p-fleet-sunset.jpg" alt="The Limitless fleet at the yard" loading="lazy"></div><div class="ph rv" style="--d:1"><img src="../img/p-hydro-vac.jpg" alt="Limitless vac truck" loading="lazy"></div><div class="ph rv" style="--d:2"><img src="../img/p-two-excavators.jpg" alt="Two Limitless excavators at a finished driveway" loading="lazy"></div></div>', 'eq') + \
            self.sec(self.sh('What customers say', None, None, 'Reviews') + self.reviews(), 'reviews')
        if self.n == 3: mid = self.line(mid)
        self.write('about.html', 'About Brandon and Limitless Plumbing and Sewer | Snohomish, WA',
                   'Family-owned since 2017. Brandon, a lifetime Snohomish County resident, answers the phone 24/7 and is on most jobs.', body + mid + self.contact(), bodycls='inner')

    def contact_page(self):
        tiles = f'''<div class="tiles"><a class="tile rv" href="{TEL}">{I_PHONE}<b>Call</b><span>{PHONE}</span></a><a class="tile rv" style="--d:1" href="{SMS}">{I_TEXT}<b>Text</b><span>{PHONE}</span></a>
<a class="tile rv" style="--d:2" href="#call"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 4h16v16H4zM4 8l8 5 8-5"/></svg><b>Send the form</b><span>We’ll call you back</span></a></div>'''
        body = f'''<section class="phero cph"><i class="pdrop" aria-hidden="true"></i><div class="wrap"><div class="pt rv"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span aria-hidden="true">/</span> <span>Contact</span></nav>
<h1>Contact Limitless Plumbing and Sewer</h1><p class="lead">Open 24/7, every day. Our team answers.</p></div>{tiles}</div></section>
'''
        mid = self.sec(f'<div class="two"><div class="rv">{self.sh("Visit the shop", None, None, "Shop")}<p class="lead">402 Pearl St<br>Snohomish, WA 98290</p><p class="mute">Open 24/7. Call ahead, we’re usually out on a job.</p><h3 style="margin-top:28px">Where we work</h3>{self.city_chips()}</div>{self.map_svg()}</div>', 'local')
        if self.n == 3: mid = self.line(mid)
        self.write('contact.html', 'Contact Us | Limitless Plumbing and Sewer, Snohomish, WA',
                   'Call or text (425) 870-2946 any time, or send the form. 402 Pearl St, Snohomish, WA. Open 24/7.',
                   body + self.contact('Tell us what’s going on') + mid, bodycls='inner contactp')

    def financing(self):
        body = self.phero('Financing for Sewer and Water Line Work', 'A sewer or water line job can come out of nowhere. You can apply for financing through Housecall Pro.',
                          'p-yard-restored.jpg', 'Front yard restored after a sewer replacement', [('index.html', 'Home'), (None, 'Financing')])
        mid = self.sec(f'''<div class="two"><div class="rv">{self.sh("How it works", None, None, "Financing")}
<ol class="ol"><li>We give you an estimate in person.</li><li>Ask about financing and we send the Housecall Pro link.</li><li>You apply. You’ll see the terms before you agree to anything.</li></ol></div>
<aside class="now rv" style="--d:1"><h3>Ready to apply?</h3><p>Apply through Housecall Pro, the system we use for estimates and invoices.</p><a class="btn pri" href="#">Apply through Housecall Pro {ARROW}</a></aside></div>''', 'fin')
        if self.n == 3: mid = self.line(mid)
        self.write('financing.html', 'Financing | Limitless Plumbing and Sewer', 'Apply for financing on sewer and water line work through Housecall Pro.', body + mid + self.contact(), bodycls='inner')

    def blog(self):
        body = self.phero('Sewer and Drain Tips from the Job Site', 'Short answers to the questions people ask us on the phone.',
                          'p-trench-gravel.jpg', 'Sewer trench with gravel bedding', [('index.html', 'Home'), (None, 'Blog')])
        mid = self.sec(self.sh('Latest posts', None, None, 'Posts') + self.post_cards(), 'blog')
        if self.n == 3: mid = self.line(mid)
        self.write('blog.html', 'Blog: Sewer, Water Line and Drain Tips | Limitless Plumbing and Sewer', 'Plain answers about sewer lines, water line leaks and drain clearing from a Snohomish crew.', body + mid + self.contact(), bodycls='inner')

    def post(self, p):
        s = SV[p['service']]
        art = ''.join(f'<{t}>{x}</{t}>' for t, x in p['body'])
        others = [x for x in POSTS if x['slug'] != p['slug']]
        body = f'''<article class="article"><i class="pdrop" aria-hidden="true"></i><div class="wrap">
<header class="ah rv"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span aria-hidden="true">/</span> <a href="blog.html">Blog</a></nav>
<h1>{p["title"]}</h1><p class="lead">{p["dek"]}</p><p class="meta">{p["date"]} · {p["read"]} · By the Limitless team</p></header>
<div class="aimg rv"><img src="../img/{p["img"]}" alt=""></div>
<div class="body">{art}
<aside class="callout"><h3>{s["name"]}</h3><p>{s["card"]} We can help.</p><div class="btns">{call_btn()}<a class="btn alt" href="{s["slug"]}.html"><span>See the service</span>{ARROW}</a></div></aside>
<p><b>Call {PHONE}, any time.</b></p></div></div></article>
'''
        mid = self.sec(self.sh('More from the blog', None, ('blog.html', 'All posts'), 'Blog') + self.post_cards(others), 'blog')
        if self.n == 3: mid = self.line(mid)
        self.write(p['slug'] + '.html', p['title'] + ' | Limitless Plumbing and Sewer', p['dek'], body + mid + self.contact(), bodycls='inner postp')

    # ---------- Limitless Underground Solutions ----------
    def ug_crumbs(self, name=None):
        return [('index.html', 'Home'), ('underground.html', 'Underground')] + ([(None, name)] if name else [])

    def ug_main_note(self, slugs):
        if not slugs: return ''
        links = ' and '.join(f'<a href="{x}.html">{SV[x]["name"].lower()}</a>' for x in slugs)
        return f'<p class="mainnote rv">The pipe work itself is on our main service pages: see {links}.</p>'

    def ug_hub(self):
        h = UG_HUB
        body = self.phero(h['h1'], h['sub'], h['img'], h['alt'], self.ug_crumbs(), kick=UG_LABEL)
        intro = f'''<div class="two"><div class="story rv">{self.sh("The digging side of Limitless", None, None, "About")}
<p>Limitless Underground Solutions handles excavation, drainage, hydro vac and land clearing. It’s the same family-owned crew as Limitless Plumbing and Sewer, and the same phone number.</p>
<p>We own every machine we bring, so we don’t wait on a rental yard or hand the job to someone else.</p></div>
<div class="side rv" style="--d:1"><div class="mini">{self.counts()}</div><p>3 excavators, a vac truck, 4 service trucks and 2 dump trucks.</p></div></div>'''
        strip = self.gallery(UG_PROJECTS[:8])
        mid = self.sec(intro, 'story') + \
            self.sec(self.sh('What we do', None, None, 'Services') + self.ug_cards(), 'svcs') + \
            self.sec(self.sh('Sewer and water lines', 'Digging for a new sewer or water line? The pipe work is on our main service pages, and the same crew digs it.') +
                     self.service_cards(['sewer-repair', 'water-line-repair'], ug=False), 'related') + \
            self.sec(self.sh('Recent jobs', None, ('underground-projects.html', 'All projects'), 'Projects') + strip, 'projects')
        if self.n == 3: mid = self.line(mid)
        self.write('underground.html', h['title'], 'Excavation, yard drainage, hydro vac and land clearing in Snohomish County from Limitless Underground Solutions. Our own equipment. Call (425) 870-2946.',
                   body + mid + self.contact(), bodycls='inner ugp', todo=UG_TODO)

    def ug_page(self, u):
        dos = ''.join(f'<li>{x}</li>' for x in u['do'])
        faq = ''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in u['faq'])
        sib = [x for x in UG if x['slug'] != u['slug']]
        relh = ''.join(f'<li><a href="{x["slug"]}.html">{x["name"]} {ARROW}</a></li>' for x in sib) + f'<li><a href="underground-projects.html">Projects {ARROW}</a></li>'
        body = self.phero(u['h1'], u['sub'], u['img'], u['alt'], self.ug_crumbs(u['name']), kick=UG_LABEL)
        mid = self.sec(f'''<div class="two"><div>{self.sh(u["do_title"], None, None, "Scope")}<ul class="ticks rv">{dos}</ul>{self.ug_main_note(u["main"])}</div>
<aside class="now rv" style="--d:1"><h3>Have a job in mind?</h3><p>Call any time. We pick up 24/7.</p>{call_btn()}</aside></div>''', 'signs') + \
            self.sec(self.sh('How a job goes', None, None, 'Process') + self.steps(u['fix'], *self.howimg(u['img'], UG.index(u) + 2)), 'how') + \
            self.sec(f'<div class="two"><div>{self.sh("Questions", None, None, "FAQ")}<div class="faq">{faq}</div></div>' +
                     f'<div class="side rv"><div class="mini">{self.counts()}</div><p>We own every machine we bring.</p><p class="fin">Financing is available through Housecall Pro. <a href="financing.html">How it works</a></p></div></div>', 'faqs') + \
            self.sec(self.sh('More from Underground', None, ('underground.html', 'Overview'), 'Related') + f'<div class="rel">{self.gallery([g for g in UG_PROJECTS if g[0] != u["img"]][:2])}<ul class="rlinks rv">{relh}</ul></div>', 'related')
        if self.n == 3: mid = self.line(mid)
        self.write(u['slug'] + '.html', u['title'], u['sub'][:155], body + mid + self.contact(), bodycls='inner svcp ugp', todo=UG_TODO)

    def ug_projects(self):
        body = self.phero('Excavation and Drainage Projects', 'Photos from real Limitless Underground Solutions jobs around Snohomish County. Tap a photo to see it bigger.',
                          'ug-trench-dig.jpg', 'Limitless excavator digging a trench', self.ug_crumbs('Projects'), kick=UG_LABEL)
        mid = self.sec(self.sh('Job photos', None, None, 'Gallery') + self.gallery(UG_PROJECTS), 'projects') + \
            self.sec(self.sh('What we do', None, None, 'Services') + self.ug_cards('underground-projects'), 'svcs')
        if self.n == 3: mid = self.line(mid)
        self.write('underground-projects.html', 'Excavation and Drainage Projects | Limitless Underground Solutions',
                   'Photos of real excavation, drainage, hydro vac and land clearing jobs by Limitless Underground Solutions in Snohomish County.',
                   body + mid + self.contact(), bodycls='inner ugp', todo=UG_TODO)

    def all(self):
        self.home(); self.services()
        for s in SERVICES: self.service(s)
        self.ug_hub()
        for u in UG: self.ug_page(u)
        self.ug_projects()
        self.areas()
        for c in CITIES: self.city(c)
        self.about(); self.contact_page(); self.financing(); self.blog()
        for p in POSTS: self.post(p)


def cover():
    tiles = ''.join(f'''<a class="tile" href="c{k}/index.html"><span class="shot"><img src="img/shot-c{k}.jpg" alt="Concept {k} homepage"></span>
<span class="in"><span class="no">Concept {k}</span><b>{c["name"]}</b><span class="go">Open concept {k} →</span></span></a>''' for k, c in CON.items())
    html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Limitless Plumbing and Sewer · Website concepts</title><meta name="description" content="Three website concepts for Limitless Plumbing and Sewer, each with a full set of pages.">
<meta name="claude:search" content="Three clickable website concepts for Limitless Plumbing and Sewer: home, services, service areas, about, contact and blog.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="css/cover.css"></head><body>
<main class="wrap"><img class="lg" src="img/logo.png" alt="Limitless Plumbing and Sewer" width="170" height="70">
<h1>Website concepts</h1><p class="lead">Three directions for the new site. Each one is a fully clickable site. Use the bar in the bottom corner to switch concepts on any page.</p>
<div class="grid">{tiles}</div>
</main></body></html>'''
    open(os.path.join(OUT, 'index.html'), 'w').write(html)


if __name__ == '__main__':
    for k in CON: Page(k).all()
    cover()
    print('ok')
