#!/usr/bin/env python3
"""build_pages.py — Salt Eyes Studio (Santa Fe NM), template v2, card t_e5083a01.
Custom identity: "salt & eye" — obsidian night hero with salt-grain speckle, warm salt-pearl
paper body, Santa Fe turquoise + muted gold accents, eye/marquise glyph, hairline gold arcs.
No builder runtime, no third-party JS.
Facts ONLY from: openingsbuzz.com opening entry 2026-11 (studio announcement: fine jewelry +
workshops, gathering space, sister makers Ritual Eyes / Salt Grass / Sky Eyes Fine Jewelry,
opened 2026-11-14, 1701 Lena St; announcing maker's IG @saltgrassjewelry = studio's web
presence); saltgrassjewelry.com own home meta + about + contact page (Salt Grass = Kristi
Frank Montaño's hand-sculpted line founded 2016; published emails); Nominatim geocode.
Built 2026-11-27. <!-- BUILT-2026-11-27 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
FACTS = json.load(open(os.path.join(HERE, "site_facts.json")))
ORIGIN = "https://salt-eyes-studio-santa-fe-demo.up.railway.app"

SITE = "Salt Eyes Studio"
CITY = "Santa Fe, New Mexico"
EMAIL = FACTS["email"]
MAILTO = "mailto:" + EMAIL
ADDR1 = "1701 Lena Street"
ADDR_FULL = "1701 Lena Street, Santa Fe, NM 87505"
IG = FACTS["ig"]
IG_H = FACTS["ig_handle"]
OG_URL = ORIGIN + "/og.png"
MAPQ = "https://www.google.com/maps?q=" + ADDR1.replace(" ", "+") + "+Santa+Fe,+NM+87505&output=embed"
NEWS_LINE = "Studio news & workshop dates: Instagram " + IG_H
NEWS_LINE_SHORT = "Studio news & workshop dates announced on Instagram"

def esc(s): return html.escape(str(s), quote=True)

# ---------------- shared chrome ----------------
EYE_GLYPH = ('<svg class="mark" viewBox="0 0 44 26" width="34" height="20" aria-hidden="true" focusable="false">'
 '<path d="M2 13C9 3 35 3 42 13 35 23 9 23 2 13Z" fill="none" stroke="#f4f2ec" stroke-width="2" stroke-linejoin="round"/>'
 '<circle cx="22" cy="13" r="5.4" fill="none" stroke="#c09b4f" stroke-width="2"/>'
 '<circle cx="35.5" cy="9.5" r="1.4" fill="#2fa28c"/></svg>')

def head(title, path, desc, ld=None):
    ld_block = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-27 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld_block}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <a class="brand" href="/">{EYE_GLYPH}<span>Salt&nbsp;Eyes&nbsp;<em>Studio</em></span></a>
  <nav aria-label="Main">
    <a href="/fine-jewelry">Fine jewelry</a>
    <a href="/workshops">Workshops</a>
    <a href="/gathering-space">Gathering space</a>
    <a href="/visit">Visit</a>
    <a href="/contact">Contact</a>
    <a class="btn call" href="{MAILTO}">Email the studio</a>
  </nav>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="site">
  <div class="fwrap">
    <p class="fbrand">{EYE_GLYPH} Salt Eyes Studio — a fine jewelry studio, workshops and a gathering space for makers in Santa Fe, New Mexico.</p>
    <address class="fnap">{esc(ADDR_FULL)} · <a href="{MAILTO}">{EMAIL}</a> · <a href="{IG}">Instagram {esc(IG_H)}</a></address>
    <p class="fhrs">Opened November 14, 2026 · {esc(NEWS_LINE_SHORT)}</p>
    <p class="footline">Lena Street arts district · Santa Fe, New Mexico</p>
  </div>
</footer>
</body>
</html>
'''

def MAPBLOCK(id_, h=380):
    return (f'<div class="mapcell"><iframe title="Map showing Salt Eyes Studio at {esc(ADDR1)}, Santa Fe, NM 87505" '
            f'src="{MAPQ}" width="100%" height="{h}" style="border:0;border-radius:12px" referrerpolicy="no-referrer-when-downgrade" '
            f'tabindex="0" loading="eager"></iframe></div>')

# ---------------- JSON-LD pieces ----------------
GEO = {"@type": "GeoCoordinates", "latitude": float(FACTS["lat"]), "longitude": float(FACTS["lon"])}
POSTAL = {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Santa Fe",
          "addressRegion": "NM", "postalCode": "87505", "addressCountry": "US"}

def ld_studio(url_root):
    return {
        "@type": "JewelryStore", "@id": url_root + "/#studio",
        "name": SITE, "url": url_root + "/", "email": EMAIL,
        "image": OG_URL, "address": POSTAL, "geo": GEO,
        "foundingDate": "2026-11-14",
        "sameAs": [IG],
    }

def ld_webpage(name, path, desc, entity=False, crumbs=None):
    node = {"@type": "WebPage", "@id": ORIGIN + path, "url": ORIGIN + path,
            "name": name, "description": desc, "inLanguage": "en"}
    if entity: node["about"] = {"@id": ORIGIN + "/#studio"}
    if crumbs: node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

def ld_crumbs(path, items):
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
                                for i, (n, u) in enumerate(items)]}

def ld_service(name, path, stype, desc):
    return {"@type": "Service", "@id": ORIGIN + path + "#service", "name": name,
            "serviceType": stype, "description": desc,
            "areaServed": {"@type": "AdministrativeArea", "name": "Santa Fe, New Mexico"},
            "provider": {"@id": ORIGIN + "/#studio"}, "url": ORIGIN + path}

def ld_graph(parts): return {"@context": "https://schema.org", "@graph": parts}

# ---------------- pages ----------------
def page_home():
    faq = [
        ("What is Salt Eyes Studio?",
         "A fine jewelry studio in Santa Fe, New Mexico. The studio was announced November 14, 2026 at 1701 Lena Street in the Lena Street arts district, offering fine jewelry and workshops alongside sister makers Ritual Eyes, Salt Grass and Sky Eyes Fine Jewelry — and doubling as a gathering space for makers and shoppers."),
        ("Who makes the jewelry there?",
         "The studio's announcement names three sister makers alongside Salt Eyes: Ritual Eyes, Salt Grass and Sky Eyes Fine Jewelry. Salt Grass — the studio's announcing maker — is the hand-sculpted Santa Fe line metal artist Kristi Frank Montaño founded in 2016."),
        ("When is the studio open?",
         "Standing open hours have not been published yet. The studio posts its news and upcoming dates on Instagram " + IG_H + ", its published web presence. For a visit, email the studio at " + EMAIL + " and it will answer from that inbox."),
        ("How do I ask about a workshop?",
         "Email " + EMAIL + ". Workshop offerings and dates are announced on the studio's Instagram, " + IG_H + ", so the inbox is the way to ask about the next session."),
    ]
    ld = ld_graph([
        {"@type": "WebSite", "@id": ORIGIN + "/#site", "url": ORIGIN + "/", "name": SITE + ", Santa Fe NM",
         "publisher": {"@id": ORIGIN + "/#studio"}, "inLanguage": "en"},
        ld_studio(ORIGIN),
        ld_webpage("Salt Eyes Studio — Fine Jewelry & Workshops, Santa Fe NM", "/",
                   "Fine jewelry studio in Santa Fe's Lena Street arts district: fine jewelry and workshops, a gathering space for makers and shoppers. Opened November 14, 2026 at 1701 Lena Street.",
                   entity=True, crumbs=True),
        ld_crumbs("/", [(SITE, "/")]),
        {"@type": "FAQPage", "@id": ORIGIN + "/#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ])
    faq_html = "".join(
        f'<div class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in faq)
    return head("Salt Eyes Studio — Fine Jewelry & Workshops, Santa Fe NM", "/",
                "Salt Eyes Studio opened November 14, 2026 at 1701 Lena Street, Santa Fe, NM: fine jewelry and workshops alongside sister makers Ritual Eyes, Salt Grass and Sky Eyes Fine Jewelry, plus a gathering space for makers and shoppers.", ld) + f'''
<section class="night">
  <svg class="eye-mark" viewBox="0 0 44 26" aria-hidden="true" focusable="false">
    <path d="M2 13C9 3 35 3 42 13 35 23 9 23 2 13Z" fill="none" stroke="#f4f2ec" stroke-width="1.4" stroke-linejoin="round"/>
    <circle cx="22" cy="13" r="5.4" fill="none" stroke="#c09b4f" stroke-width="1.4"/>
  </svg>
  <div class="wrap hero">
    <p class="eyebrow">Fine jewelry studio · Lena Street arts district · Santa Fe, New Mexico</p>
    <h1>Fine jewelry, workshops, and a studio that doubles as a gathering place.</h1>
    <p class="lead">Salt Eyes Studio opened November 14, 2026 at {esc(ADDR1)} in Santa Fe. Its announcement is built around fine jewelry and workshops — kept company by sister makers Ritual Eyes, Salt&nbsp;Grass and Sky&nbsp;Eyes Fine Jewelry — and the studio doubles as a gathering space for makers and shoppers alike.</p>
    <p class="cta-row"><a class="btn solid" href="/fine-jewelry">See what the studio carries</a> <a class="btn ghost" href="{MAILTO}">Email the studio</a></p>
    <p class="openline">{esc(ADDR_FULL)}<br>{esc(NEWS_LINE)}</p>
  </div>
  <svg class="hairline" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true" focusable="false">
    <path d="M0 42C240 10 480 54 720 30 960 6 1200 50 1440 26" fill="none" stroke="#c09b4f" stroke-width="2"/>
    <circle cx="360" cy="34" r="3" fill="#2fa28c"/><circle cx="900" cy="16" r="3" fill="#f4f2ec"/><circle cx="1140" cy="38" r="3" fill="#2fa28c"/>
  </svg>
</section>

<section class="strip">
  <div class="wrap quote-grid">
    <blockquote>
      <p>A fine jewelry studio, offering fine jewelry and workshops — alongside sister makers Ritual Eyes, Salt Grass and Sky Eyes Fine Jewelry.</p>
      <cite>The studio&rsquo;s opening announcement, November 2026</cite>
    </blockquote>
    <div class="story">
      <h2>Four makers, one room</h2>
      <p>Salt Eyes Studio is the newest name on Lena Street. It came into being on November 14, 2026, announced by Salt Grass — the hand-sculpted Santa Fe jewelry line metal artist Kristi Frank Montaño founded in 2016 — with Ritual Eyes and Sky Eyes Fine Jewelry standing beside it as sister makers.</p>
      <p>The studio is more than a counter: it doubles as a gathering space, a place where makers and shoppers end up in the same room. What&rsquo;s on the bench and when the doors are open rides on the studio&rsquo;s Instagram, {esc(IG_H)}.</p>
      <p class="cta-row"><a class="btn line" href="/gathering-space">The gathering space</a></p>
    </div>
  </div>
</section>

<section class="cards">
  <div class="wrap">
    <h2 class="sec">Inside the studio</h2>
    <div class="grid3">
      <article class="card">
        <h3><a href="/fine-jewelry">Fine jewelry</a></h3>
        <p>The heart of the announcement: fine jewelry made and kept where it&rsquo;s sold, worked alongside Salt Grass, Ritual Eyes and Sky Eyes Fine Jewelry.</p>
        <p class="more"><a href="/fine-jewelry">The work →</a></p>
      </article>
      <article class="card">
        <h3><a href="/workshops">Workshops</a></h3>
        <p>Workshops are part of what the studio offers. Dates and details are announced on {esc(IG_H)}; the inbox takes questions any day.</p>
        <p class="more"><a href="/workshops">Hands at the bench →</a></p>
      </article>
      <article class="card">
        <h3><a href="/gathering-space">Gathering space</a></h3>
        <p>Between the jewelry and the classes, the studio doubles as a gathering space for makers and shoppers alike, on the arts strip downtown.</p>
        <p class="more"><a href="/gathering-space">Who it&rsquo;s for →</a></p>
      </article>
    </div>
  </div>
</section>

<section class="findus">
  <div class="wrap find-grid">
    <div>
      <h2>Find it on Lena Street</h2>
      <ul class="hrs">
        <li><span>The studio</span><b>{esc(ADDR1)}</b></li>
        <li><span>Dates &amp; openings</span><b>{esc(IG_H)}</b></li>
        <li><span>Questions</span><b>Answered from the inbox</b></li>
      </ul>
      <p>Santa Fe&rsquo;s Lena Street arts district — a block of working artist studios — is the studio&rsquo;s address, shared with its sister makers. Standing open hours aren&rsquo;t published yet; the studio announces them as it sets them.</p>
      <p class="cta-row"><a class="btn solid dark" href="{MAILTO}">Email the studio</a> <a class="btn line" href="/visit">Visit page</a></p>
    </div>
    {MAPBLOCK("m-home")}
  </div>
</section>

<section class="faq">
  <div class="wrap">
    <h2 class="sec">Questions people ask</h2>
    <div class="faq-grid">{faq_html}</div>
  </div>
</section>
''' + FOOTER

def page_fine_jewelry():
    ld = ld_graph([
        ld_service("Fine jewelry", "/fine-jewelry",
                   "Fine jewelry", "Fine jewelry offered at Salt Eyes Studio, 1701 Lena Street, Santa Fe NM — made and kept where it is sold, alongside sister makers Ritual Eyes, Salt Grass and Sky Eyes Fine Jewelry."),
        ld_webpage("Fine Jewelry — Salt Eyes Studio, Santa Fe NM", "/fine-jewelry",
                   "What Salt Eyes Studio carries: fine jewelry worked alongside Salt Grass, Ritual Eyes and Sky Eyes Fine Jewelry in Santa Fe's Lena Street arts district.",
                   entity=True, crumbs=True),
        ld_crumbs("/fine-jewelry", [(SITE, "/"), ("Fine jewelry", "/fine-jewelry")]),
    ])
    return head("Fine Jewelry — Salt Eyes Studio, Santa Fe NM", "/fine-jewelry",
                "Fine jewelry at Salt Eyes Studio, 1701 Lena Street, Santa Fe NM — the studio announced fine jewelry and workshops on November 14, 2026, alongside sister makers Ritual Eyes, Salt Grass and Sky Eyes Fine Jewelry.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">What the announcement leads with</p>
  <h1>Fine jewelry, made where it&rsquo;s sold</h1>
  <p class="lead">Salt Eyes Studio&rsquo;s opening announcement is built on two things: fine jewelry and workshops. This is the jewelry side — pieces made in the same room they&rsquo;re offered from, in Santa Fe&rsquo;s Lena Street arts district.</p>
</div></section>

<section class="detail">
  <div class="wrap dgrid">
    <article class="ditem">
      <h2>The studio&rsquo;s own work</h2>
      <p>Salt Eyes is announced as a fine jewelry studio first. What&rsquo;s on the bench rotates as the work comes off it — the current pieces and what&rsquo;s next are posted on the studio&rsquo;s Instagram, <a href="{IG}">{esc(IG_H)}</a>.</p>
    </article>
    <article class="ditem">
      <h2>Salt Grass, the announcing maker</h2>
      <p>Salt Eyes&rsquo; announcing maker is Salt Grass — the hand-sculpted Santa Fe jewelry line metal artist Kristi Frank Montaño founded in 2016, known for custom engagement rings and wedding bands. Its own shop is <a href="https://saltgrassjewelry.com">saltgrassjewelry.com</a>.</p>
    </article>
    <article class="ditem">
      <h2>Ritual Eyes &amp; Sky Eyes Fine Jewelry</h2>
      <p>Named alongside Salt Eyes and Salt Grass in the studio&rsquo;s announcement, Ritual Eyes and Sky Eyes Fine Jewelry are the third and fourth makers of the Salt Eyes room.</p>
    </article>
    <article class="ditem">
      <h2>Seeing it in person</h2>
      <p>The studio keeps its hours and openings on Instagram rather than on a board by the door. {esc(NEWS_LINE)} — or email <a href="{MAILTO}">{EMAIL}</a> and the studio answers from that inbox.</p>
    </article>
  </div>
  <div class="wrap cta-band">
    <p>Curious about a piece, a commission question, or what&rsquo;s on the bench this week?</p>
    <p class="cta-row"><a class="btn solid dark" href="{MAILTO}">Email the studio</a> <a class="btn line" href="/visit">Hours &amp; directions</a></p>
  </div>
</section>
''' + FOOTER

def page_workshops():
    ld = ld_graph([
        ld_service("Jewelry workshops", "/workshops",
                   "Workshops", "Workshops offered at Salt Eyes Studio, 1701 Lena Street, Santa Fe NM — dates and sessions announced on the studio's Instagram, @saltgrassjewelry; questions answered by email."),
        ld_webpage("Jewelry Workshops — Salt Eyes Studio, Santa Fe NM", "/workshops",
                   "Workshops at Salt Eyes Studio in Santa Fe: part of the studio's announcement alongside fine jewelry. Dates are announced on Instagram; email the studio to ask about sessions.",
                   entity=True, crumbs=True),
        ld_crumbs("/workshops", [(SITE, "/"), ("Workshops", "/workshops")]),
    ])
    return head("Jewelry Workshops — Salt Eyes Studio, Santa Fe NM", "/workshops",
                "Workshops are part of what Salt Eyes Studio offers in Santa Fe. Session dates are announced on the studio's Instagram @saltgrassjewelry — email the studio to ask about the next one.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">The bench is for more than the makers</p>
  <h1>Workshops at the studio</h1>
  <p class="lead">Workshops sit in Salt Eyes Studio&rsquo;s opening announcement right beside the fine jewelry — teaching is part of what the studio is for. Dates and offerings are announced as they&rsquo;re set.</p>
</div></section>

<section class="detail">
  <div class="wrap dgrid">
    <article class="ditem">
      <h2>What&rsquo;s announced so far</h2>
      <p>The studio announced itself — fine jewelry and workshops — on November 14, 2026. Session-by-session dates land on its Instagram, <a href="{IG}">{esc(IG_H)}</a>, the studio&rsquo;s published web presence.</p>
    </article>
    <article class="ditem">
      <h2>Who teaches</h2>
      <p>The studio shares its space with the sister makers it was announced alongside — Salt Grass, Ritual Eyes and Sky Eyes Fine Jewelry — working jewelers at benches in the same room.</p>
    </article>
    <article class="ditem">
      <h2>How dates get out</h2>
      <p>No standing calendar has been published yet. When a workshop date is set, it&rsquo;s posted on {esc(IG_H)} first — that page is the studio&rsquo;s board for news.</p>
    </article>
    <article class="ditem">
      <h2>Ask about the next session</h2>
      <p>Want a workshop before it&rsquo;s advertised? Email <a href="{MAILTO}">{EMAIL}</a> — questions are answered from the studio&rsquo;s inbox, and interest tells the makers what to schedule.</p>
    </article>
  </div>
  <div class="wrap cta-band">
    <p>Tell the studio what you&rsquo;d want to learn — the inbox is how makers hear it.</p>
    <p class="cta-row"><a class="btn solid dark" href="{MAILTO}">Email the studio</a> <a class="btn line" href="/gathering-space">The gathering space</a></p>
  </div>
</section>
''' + FOOTER

def page_gathering():
    ld = ld_graph([
        ld_service("Maker gathering space", "/gathering-space",
                   "Gathering space", "Salt Eyes Studio, 1701 Lena Street, Santa Fe NM, doubles as a gathering space for makers and shoppers — announced November 14, 2026 in Santa Fe's Lena Street arts district."),
        ld_webpage("Makers & Gathering Space — Salt Eyes Studio, Santa Fe NM", "/gathering-space",
                   "Salt Eyes Studio doubles as a gathering space for makers and shoppers alike, on Lena Street in Santa Fe's arts district. Announced November 14, 2026.",
                   entity=True, crumbs=True),
        ld_crumbs("/gathering-space", [(SITE, "/"), ("Gathering space", "/gathering-space")]),
    ])
    return head("Makers & Gathering Space — Salt Eyes Studio, Santa Fe NM", "/gathering-space",
                "Salt Eyes Studio doubles as a gathering space for makers and shoppers alike — a jewelry studio on Lena Street in Santa Fe's arts district, announced November 14, 2026.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">&ldquo;For makers and shoppers alike&rdquo;</p>
  <h1>A gathering space that happens to sell fine jewelry</h1>
  <p class="lead">Salt Eyes Studio&rsquo;s announcement says it plainly: the studio doubles as a gathering space for makers and shoppers alike. It&rsquo;s a jewelry shop that expects people to come for the conversation, not only the purchase.</p>
</div></section>

<section class="detail">
  <div class="wrap dgrid">
    <article class="ditem">
      <h2>On the arts strip</h2>
      <p>The studio sits at {esc(ADDR1)} in Santa Fe&rsquo;s Lena Street arts district — a block of working studios and galleries downtown, where the doors tend to stay open.</p>
    </article>
    <article class="ditem">
      <h2>Makers, with room for more</h2>
      <p>Salt Eyes was announced as home to several makers — itself, Salt Grass, Ritual Eyes and Sky Eyes Fine Jewelry. A studio built around four benches is a room where makers end up trading more than shelf space.</p>
    </article>
    <article class="ditem">
      <h2>Shoppers welcome</h2>
      <p>&ldquo;Shoppers alike&rdquo; is part of the announcement for a reason: the studio&rsquo;s fine jewelry is open to anyone who walks in — dates on the studio&rsquo;s Instagram, <a href="{IG}">{esc(IG_H)}</a>.</p>
    </article>
    <article class="ditem">
      <h2>Bring your makers&rsquo; group</h2>
      <p>Artists&rsquo; groups, gallery walks, a class passing through downtown: email <a href="{MAILTO}">{EMAIL}</a> and the studio will answer about gathering there.</p>
    </article>
  </div>
  <div class="wrap cta-band">
    <p>Planning a visit, a group, or a first look at the benches?</p>
    <p class="cta-row"><a class="btn solid dark" href="{MAILTO}">Email the studio</a> <a class="btn line" href="/visit">Hours &amp; directions</a></p>
  </div>
</section>
''' + FOOTER

def page_visit():
    ld = ld_graph([
        ld_studio(ORIGIN),
        ld_webpage("Visit — Salt Eyes Studio, Santa Fe NM", "/visit",
                   "Salt Eyes Studio at 1701 Lena Street, Santa Fe, NM 87505, in the Lena Street arts district. Dates and open days announced on Instagram @saltgrassjewelry; email the studio to plan a visit.",
                   entity=True, crumbs=True),
        ld_crumbs("/visit", [(SITE, "/"), ("Visit", "/visit")]),
    ])
    return head("Visit — Salt Eyes Studio, 1701 Lena St, Santa Fe NM", "/visit",
                "Salt Eyes Studio: 1701 Lena Street, Santa Fe, NM 87505 — Lena Street arts district. Open days and events are announced on Instagram @saltgrassjewelry; email kristi@saltgrassjewelry.com to plan a visit.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Come by</p>
  <h1>Visit the studio</h1>
  <p class="lead">Salt Eyes Studio is at {esc(ADDR1)} in Santa Fe, in the middle of the Lena Street arts district. Announced open November 14, 2026 — open days and events are posted on {esc(IG_H)} as they&rsquo;re set.</p>
</div></section>

<section class="visit">
  <div class="wrap vgrid">
    <div class="vinfo">
      <h2>Hours</h2>
      <p class="note-h">Standing open hours haven&rsquo;t been published yet — the studio announces its days on Instagram. Email <a href="{MAILTO}">{EMAIL}</a> and it&rsquo;ll tell you when it&rsquo;ll next be at the bench.</p>
      <h2>Find the door</h2>
      <address class="big">{esc(ADDR_FULL)}<br><a href="{MAILTO}">{EMAIL}</a><br><a href="{IG}">Instagram {esc(IG_H)}</a></address>
      <p class="cta-row"><a class="btn solid dark" href="{MAILTO}">Email the studio</a> <a class="btn line" href="/contact">Contact form</a></p>
      <h2>The block</h2>
      <p>Lena Street is Santa Fe&rsquo;s working arts strip — studios and galleries between Cerrillos and Alta Vista avenues, a short walk south of the Plaza. Salt Eyes shares its building block with sister makers Salt Grass, Ritual Eyes and Sky Eyes Fine Jewelry.</p>
    </div>
    {MAPBLOCK("m-visit", 460)}
  </div>
</section>
''' + FOOTER

def page_contact():
    ld = ld_graph([
        ld_studio(ORIGIN),
        ld_webpage("Contact — Salt Eyes Studio, Santa Fe NM", "/contact",
                   "Contact Salt Eyes Studio: email kristi@saltgrassjewelry.com, use the form, or find it at 1701 Lena Street, Santa Fe, NM 87505.",
                   entity=True, crumbs=True),
        ld_crumbs("/contact", [(SITE, "/"), ("Contact", "/contact")]),
    ])
    return head("Contact — Salt Eyes Studio, Santa Fe NM", "/contact",
                "Email kristi@saltgrassjewelry.com or send a note through this form — workshops, commissions, visits and gathering requests all land the same inbox. 1701 Lena Street, Santa Fe, NM 87505.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">One inbox, every question</p>
  <h1>Contact</h1>
  <p class="lead">Workshops, commissions, visit questions, gathering requests — they all reach the same inbox. The studio&rsquo;s news and workshop dates ride on <a href="{IG}">Instagram {esc(IG_H)}</a>, the studio&rsquo;s published web presence.</p>
</div></section>

<section class="contact">
  <div class="wrap cgrid">
    <form class="cform" method="post" action="/contact">
      <div class="frow">
        <label for="f-name">Your name<input id="f-name" name="name" type="text" maxlength="120" required autocomplete="name"></label>
        <label for="f-phone">Phone (optional)<input id="f-phone" name="phone" type="tel" maxlength="40" autocomplete="tel"></label>
      </div>
      <label for="f-email">Email (optional)<input id="f-email" name="email" type="email" maxlength="160" autocomplete="email"></label>
      <label for="f-msg">Message<textarea id="f-msg" name="message" rows="5" maxlength="2000" required placeholder="Workshops, commissions, a visit — what's on your mind?"></textarea></label>
      <p><button class="btn solid dark wide" type="submit">Send to the studio</button></p>
      <p class="note">The studio answers from the same email listed here — {EMAIL}.</p>
    </form>
    <aside class="cinfo">
      <address class="big">{SITE}<br>{esc(ADDR_FULL)}<br><a href="{MAILTO}">{EMAIL}</a><br><a href="{IG}">Instagram {esc(IG_H)}</a></address>
      <p class="note-h">Salt Eyes&rsquo; announcements — and this email — run through Salt Grass, the sister maker that announced the studio; questions are answered from that inbox.</p>
      {MAPBLOCK("m-contact", 300)}
    </aside>
  </div>
</section>
''' + FOOTER

def page_privacy():
    ld = ld_graph([
        ld_studio(ORIGIN),
        ld_webpage("Privacy — Salt Eyes Studio, Santa Fe NM", "/privacy",
                   "How the Salt Eyes Studio contact form works: no analytics, no trackers, no third-party scripts.",
                   entity=True, crumbs=True),
        ld_crumbs("/privacy", [(SITE, "/"), ("Privacy", "/privacy")]),
    ])
    return head("Privacy — Salt Eyes Studio, Santa Fe NM", "/privacy",
                "Salt Eyes Studio's website: no analytics, no cookies of its own, no third-party scripts — the contact form just sends a message to the studio.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Short and honest</p>
  <h1>Privacy</h1>
</div></section>

<section class="legal">
  <div class="wrap">
    <h2>What this site does</h2>
    <p>This is the studio&rsquo;s own website: static pages, one contact form, and an embedded Google Map. It runs no analytics, no advertising trackers and no third-party scripts, and it sets no cookies of its own. The embedded map may set cookies under Google&rsquo;s own policy once you interact with it.</p>
    <h2>The contact form</h2>
    <p>What you type — name, phone, email, message — is delivered to {SITE}&rsquo;s inbox ({EMAIL}) for the sole purpose of answering you. It is not added to any list, sold, or shared. Ask and we&rsquo;ll confirm what we hold.</p>
    <h2>Questions</h2>
    <p>Write {EMAIL}, or find the studio at {esc(ADDR_FULL)} — the studio answers from the same inbox the form posts to.</p>
    <p class="note">Effective November 27, 2026. This page explains this website only; the studio&rsquo;s in-shop practices are the studio&rsquo;s business.</p>
  </div>
</section>
''' + FOOTER

def page_404():
    return head("Page not found — Salt Eyes Studio", "/404",
                "That page isn't here. Back to Salt Eyes Studio's fine jewelry, workshops, gathering space, visit or contact pages.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">404</p>
  <h1>That one isn&rsquo;t on the bench.</h1>
  <p class="lead">The page you asked for isn&rsquo;t here. Start over from somewhere it is:</p>
  <p class="cta-row"><a class="btn solid dark" href="/fine-jewelry">Fine jewelry</a> <a class="btn line" href="/visit">Visit</a> <a class="btn line" href="/contact">Contact</a></p>
</div></section>
''' + FOOTER

def page_thanks():
    return head("Message sent — Salt Eyes Studio", "/thanks",
                "Thanks — your message is on its way to Salt Eyes Studio's inbox. Email is kristi@saltgrassjewelry.com.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">Sent</p>
  <h1>Your note is on its way.</h1>
  <p class="lead">It lands in the studio&rsquo;s inbox — the same one at <a href="{MAILTO}">{EMAIL}</a> — and the answer comes back from there. For live dates, {esc(NEWS_LINE)}.</p>
  <p class="cta-row"><a class="btn solid dark" href="/">Back to the studio</a> <a class="btn line" href="/fine-jewelry">Fine jewelry</a></p>
</div></section>
''' + FOOTER

# ---------------- stylesheet ----------------
CSS = r'''/* Salt Eyes Studio — obsidian night + salt pearl + Santa Fe turquoise + muted gold.
Hand-rolled, no frameworks. Salt-grain speckle is layered radial gradients, no images. */
:root{
  --night:#15171c; --night-2:#1f232b; --ink:#1c1f26; --salt:#f4f2ec; --paper:#ece7dc;
  --line:#d5cec0; --gold:#a5813a; --gold-hi:#c09b4f; --turq:#1f7f6e; --turq-hi:#2fa28c;
  --dim:#b9bcc4; --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:ui-sans-serif,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
*{margin:0}
html{scroll-behavior:smooth}
body{font-family:var(--sans);color:var(--ink);background:var(--salt);line-height:1.55;font-size:17px}
h1,h2,h3,.brand,blockquote p{font-family:var(--serif);font-weight:700;line-height:1.12;letter-spacing:-.01em}
h1{font-size:clamp(2.1rem,5.2vw,3.4rem)}
h2{font-size:clamp(1.35rem,3vw,1.9rem)}
h3{font-size:1.15rem}
a{color:var(--gold)}
a:hover{color:var(--turq-hi)}
img{max-width:100%;height:auto}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}
html,body{overflow-x:clip}
.skip:focus{left:12px;top:12px;background:var(--gold);color:#fff;padding:8px 14px;border-radius:8px;z-index:9}
address{font-style:normal}

/* header */
header.site{position:sticky;top:0;z-index:8;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;padding:14px 24px;background:var(--night);border-bottom:1px solid rgba(244,242,236,.18)}
.brand{display:flex;align-items:center;gap:10px;color:var(--salt);text-decoration:none;font-size:1.18rem}
.brand em{font-style:normal;color:var(--gold-hi)}
.brand .mark{flex:0 0 auto}
nav{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
nav a{color:var(--dim);text-decoration:none;font-weight:600;font-size:.95rem}
nav a:hover{color:#fff}
.btn{display:inline-block;border-radius:999px;padding:11px 22px;font-weight:700;font-size:.95rem;text-decoration:none;border:2px solid transparent;cursor:pointer}
.btn.solid{background:var(--gold);color:#fff}
.btn.solid:hover{background:var(--gold-hi);color:#fff}
.btn.solid.dark{background:var(--turq)}
.btn.solid.dark:hover{background:var(--turq-hi);color:#fff}
.btn.ghost{border-color:rgba(244,242,236,.55);color:var(--salt)}
.btn.ghost:hover{border-color:#fff;color:#fff}
.btn.line{border-color:var(--line);color:var(--ink)}
.btn.line:hover{border-color:var(--gold);color:var(--gold)}
.btn.call{background:var(--turq);color:#fff;padding:9px 18px}
.btn.call:hover{background:var(--turq-hi);color:#fff}
.btn.wide{width:100%;text-align:center;font-family:var(--sans)}

/* hero — night with salt-grain speckle */
.night{position:relative;background:radial-gradient(rgba(244,242,236,.06) 1px, transparent 1.6px),radial-gradient(rgba(47,162,140,.07) 1px, transparent 1.6px),linear-gradient(180deg,var(--night) 0%,var(--night-2) 100%);background-size:26px 26px,42px 42px,100% 100%;color:var(--salt);padding:74px 24px 96px}
.hero{max-width:880px;position:relative}
.eye-mark{position:absolute;right:calc(24px - 2.5vw);top:12px;width:min(38vw,300px);height:auto;opacity:.16;pointer-events:none}
.eyebrow{font-family:var(--sans);text-transform:uppercase;letter-spacing:.16em;font-size:.78rem;font-weight:800;color:var(--gold-hi);margin-bottom:14px}
.night h1{color:var(--salt);margin-bottom:18px}
.lead{font-size:1.13rem;max-width:36em;color:var(--dim)}
.night .lead a{color:var(--gold-hi)}
.cta-row{display:flex;gap:14px;flex-wrap:wrap;margin-top:24px}
.openline{margin-top:26px;color:var(--dim);font-size:.95rem}
.hairline{display:block;width:100%;height:54px;margin-top:56px}

/* announcement strip */
.strip{background:var(--salt);padding:60px 24px 26px}
.quote-grid{display:grid;grid-template-columns:minmax(340px,1.1fr) minmax(340px,1fr);gap:48px;align-items:start}
blockquote{border:0;border-top:3px solid var(--gold-hi);padding-top:22px}
blockquote p{font-size:clamp(1.3rem,2.6vw,1.7rem);font-family:var(--serif);line-height:1.35}
blockquote cite{display:block;margin-top:14px;font-style:normal;color:#6a6555;font-size:.95rem}
.story h2{margin-bottom:14px}
.story p+p{margin-top:14px}

/* cards */
.cards{background:var(--salt);padding:42px 24px 54px}
.sec{margin-bottom:26px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}
.card{background:#fbf9f3;border:1px solid var(--line);border-top:3px solid var(--turq);border-radius:14px;padding:26px 24px;box-shadow:0 1px 0 rgba(28,31,38,.05)}
.card:nth-child(2){border-top-color:var(--gold-hi)}
.card:nth-child(3){border-top-color:var(--night)}
.card h3 a{color:var(--ink);text-decoration:none}
.card h3 a:hover{color:var(--turq)}
.card p{margin-top:10px;color:#3f434b}
.card .more{margin-top:16px;font-weight:700}
.card .more a{text-decoration:none}

/* find-us band — turquoise night */
.findus{background:linear-gradient(180deg,var(--turq),#176055);color:#eaf5f2;padding:64px 24px}
.findus h2{color:#fff;margin-bottom:16px}
.findus p{color:#d5e8e2}
.find-grid{display:grid;grid-template-columns:minmax(320px,1fr) minmax(340px,1.15fr);gap:44px;align-items:center}
ul.hrs{list-style:none;padding:0;margin:0 0 20px}
ul.hrs li{display:flex;justify-content:space-between;gap:22px;padding:10px 16px;border-bottom:1px solid rgba(234,245,242,.3)}
.findus ul.hrs li:first-child{border-top:1px solid rgba(234,245,242,.3)}
ul.hrs span{font-weight:600}
ul.hrs b{font-family:var(--serif);font-weight:700}
.mapcell{width:100%;min-width:0}
.mapcell iframe{display:block;width:100%;min-height:280px}

/* faq */
.faq{background:var(--salt);padding:52px 24px 70px}
.faq-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.qa{background:#fbf9f3;border:1px solid var(--line);border-radius:12px;padding:22px}
.qa h3{color:var(--turq)}
.qa p{margin-top:10px;color:#3f434b}

/* inner page heads */
.pagehead{background:linear-gradient(180deg,var(--night),var(--night-2));color:var(--salt);padding:56px 24px 44px;border-bottom:3px solid var(--gold-hi)}
.pagehead h1{color:var(--salt);margin-bottom:14px}
.pagehead .lead{color:var(--dim)}
.pagehead .lead a{color:var(--gold-hi)}
.pagehead.slim{padding:64px 24px 56px;text-align:center}
.pagehead.slim .cta-row{justify-content:center}

/* detail pages */
.detail{padding:52px 24px 30px;background:var(--salt)}
.dgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:26px}
.ditem{background:#fbf9f3;border:1px solid var(--line);border-radius:14px;padding:26px 24px}
.ditem h2{font-size:1.3rem;border-bottom:2px solid var(--gold-hi);padding-bottom:10px;margin-bottom:12px}
.ditem p+p{margin-top:12px}
.cta-band{max-width:1080px;margin:34px auto 0;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:26px 28px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.cta-band p{margin:0;font-family:var(--serif);font-size:1.15rem}
.cta-band .cta-row{margin-top:0}
.detail .cta-band{margin-left:auto;margin-right:auto;padding-left:28px;padding-right:28px}

/* visit */
.visit{padding:52px 24px 64px;background:var(--salt)}
.vgrid{display:grid;grid-template-columns:minmax(320px,1fr) minmax(340px,1.15fr);gap:44px;align-items:start}
.vinfo h2{margin:22px 0 12px}
address.big{font-family:var(--serif);font-size:1.18rem;line-height:1.5;margin:10px 0 18px}
.note-h{color:#5c5849;font-size:1rem;margin:8px 0 14px}

/* contact */
.contact{padding:52px 24px 64px;background:var(--salt)}
.cgrid{display:grid;grid-template-columns:minmax(320px,1.25fr) minmax(280px,.85fr);gap:44px;align-items:start}
.cform{background:#fbf9f3;border:1px solid var(--line);border-radius:14px;padding:30px 28px}
.cform label{display:flex;flex-direction:column;gap:6px;font-weight:700;font-size:.95rem;margin-bottom:16px}
.frow{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cform input,.cform textarea{font:inherit;font-weight:400;padding:11px 13px;border:1px solid var(--line);border-radius:9px;background:#fff;color:var(--ink);width:100%}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--turq);border-color:var(--turq)}
.cinfo .mapcell{margin-top:18px}

/* legal */
.legal{padding:48px 24px 64px;background:var(--salt)}
.legal h2{margin:24px 0 10px}
.legal p+p{margin-top:14px}
.legal .wrap{max-width:760px}

/* footer */
footer.site{background:var(--night);color:var(--dim);padding:48px 24px 40px;border-top:3px solid var(--gold-hi)}
.fwrap{max-width:1080px;margin:0 auto}
.fbrand{font-family:var(--serif);font-size:1.12rem;color:var(--salt);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.fnap{margin-top:14px}
.fhrs{margin-top:8px}
footer.site a{color:var(--gold-hi);text-decoration:none}
footer.site a:hover{color:#fff;text-decoration:underline}
.footline{margin-top:20px;font-size:.85rem;color:#8d919b}

/* light secondary buttons on dark bands */
.findus .btn.line,.pagehead .btn.line{border-color:rgba(234,245,242,.5);color:#eaf5f2}
.findus .btn.line:hover,.pagehead .btn.line:hover{border-color:var(--gold-hi);color:var(--gold-hi)}

@media (max-width:900px){
  .quote-grid,.find-grid,.vgrid,.cgrid,.dgrid,.faq-grid{grid-template-columns:1fr}
  .eye-mark{opacity:.1}
}
@media (max-width:640px){
  header.site{padding:12px 16px}
  nav{gap:14px}
  .night{padding:56px 16px 64px}
  .hairline{margin-top:36px}
  .cta-band{flex-direction:column;align-items:flex-start}
  .frow{grid-template-columns:1fr}
  .mapcell iframe{min-height:260px}
}
'''

def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_home(),
        "fine-jewelry.html": page_fine_jewelry(),
        "workshops.html": page_workshops(),
        "gathering-space.html": page_gathering(),
        "visit.html": page_visit(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "404.html": page_404(),
        "thanks.html": page_thanks(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as f:
            f.write(doc)
        print("wrote", name, len(doc.encode()), "bytes")
    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    print("wrote style.css", len(CSS.encode()), "bytes")
    core = ["/", "/fine-jewelry", "/workshops", "/gathering-space", "/visit", "/contact", "/privacy"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{ORIGIN}{p}</loc><lastmod>2026-11-27</lastmod></url>\n" for p in core) + "</urlset>\n"
    open(os.path.join(PUBLIC, "sitemap.xml"), "w").write(sm)
    rb = f"""User-agent: *
Allow: /
Disallow: /thanks
Disallow: /open
Disallow: /healthz

Sitemap: {ORIGIN}/sitemap.xml
"""
    open(os.path.join(PUBLIC, "robots.txt"), "w").write(rb)
    fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#15171c"/><path d="M6 32C14 18 50 18 58 32 50 46 14 46 6 32Z" fill="none" stroke="#f4f2ec" stroke-width="3.4" stroke-linejoin="round"/><circle cx="32" cy="32" r="8" fill="none" stroke="#c09b4f" stroke-width="3.4"/><circle cx="50" cy="22" r="2.6" fill="#2fa28c"/></svg>\n'''
    open(os.path.join(PUBLIC, "favicon.svg"), "w").write(fav)
    print("wrote sitemap.xml, robots.txt, favicon.svg")

if __name__ == "__main__":
    main()
