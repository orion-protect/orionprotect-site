import re, json, html, sys, os
R = sys.argv[1]
idx = open(os.path.join(R, 'index.html'), encoding='utf8').read()
URL = 'https://orionprotect.fr/'
CID = 'https://www.google.com/maps?cid=12117414902407137103'

def grab(pattern):
    m = re.search(pattern, idx, re.S); assert m, pattern; return m.group(0)

head_links = grab(r'<link rel="icon".*?<link rel="stylesheet"[^>]*>')
header = grab(r'<header class="site-header">.*?</header>')
footer = grab(r'<footer class="site-footer">.*?</footer>')
badge = grab(r'<a class="avis-google-badge".*?</a>')
brands = grab(r'<section class="films-ppf-covering-orion-protect".*?</section>')
devis = grab(r'<section class="devis-covering-ppf-orion-protect".*?</section>')
avis = grab(r'<section class="avis-clients-ppf-covering-orion-protect".*?</section>')
carte = grab(r'<section class="carte-zone-intervention-orion-protect".*?</section>')
scripts = grab(r'<script src="assets/main\.js[^"]*" defer></script>')

def retag(block, base, new):
    """Garde la classe de style existante, ajoute la classe/id du mot-clé de la page."""
    return block.replace(f'<section class="{base}" id="{base}"', f'<section class="{base} {new}" id="{new}"', 1)

def img(name, alt, sizes, lazy=True, big=True):
    ws = [w for w in (500, 900, 1400) if (big or w < 1400) and os.path.exists(os.path.join(R, f'assets/img/{name}-{w}.webp'))]
    sets = ', '.join(f'assets/img/{name}-{w}.webp {w}w' for w in ws)
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="assets/img/{name}-900.webp" srcset="{sets}" sizes="{sizes}" alt="{alt}"{extra}>'

AREA = [('AdministrativeArea', n) for n in ['Île-de-France', 'Seine-et-Marne', 'Seine-Saint-Denis', 'Val-de-Marne', 'Essonne']]

def page(p):
    k = p['kw']  # ex. pose-film-ppf-orion-protect
    esc = lambda t: html.escape(t, quote=False)
    # Haut de page (même structure que l'accueil)
    hero = f'''<section class="hero-covering-ppf-paris-orion-protect hero-{k}" id="hero-{k}">
  <div class="wrap hero-in">
    <div>
      <h1 class="eyebrow">{p['h1']}</h1>
      <div class="hero-title">{p['slogan']}</div>
      <p class="lead">{p['lead']}</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#devis-{k}">Demander un devis</a>
        <a class="btn btn-ghost" href="#tarifs-{k}">Voir les tarifs</a>
      </div>
      {badge}
    </div>
    <div class="hero-photo">{img(p['hero_img'][0], p['hero_img'][1], '(max-width: 1100px) 100vw, 530px', lazy=False, big=False)}</div>
  </div>
</section>'''
    # Détail de la prestation (blocs « service » de l'accueil)
    arts = ''
    for i, a in enumerate(p['articles']):
        rev = ' rev' if i % 2 else ''
        ph = f'<div class="service-photo">{img(a["img"][0], a["img"][1], "(max-width: 860px) 100vw, 644px")}</div>' if a.get('img') else ''
        if not ph: rev = ' sans-photo'
        tags = ''.join(f'<span>{t}</span>' for t in a.get('tags', []))
        body = f'''<div class="service-body">
        <p class="eyebrow">{a['eyebrow']}</p>
        <h3>{a['h3']}</h3>
        <p class="desc">{a['desc']}</p>
        <ul class="list">{''.join(f'<li>{x}</li>' for x in a['list'])}</ul>
        {f'<div class="tags">{tags}</div>' if tags else ''}
      </div>'''
        inner = body if not ph else ((body + '\n      ' + ph) if rev else (ph + '\n      ' + body))
        arts += f'''
    <article class="service{rev}" id="{a['id']}">
      {inner}
    </article>
'''
    detail = f'''<section class="services-covering-ppf-marquage-orion-protect prestation-{k}" id="prestation-{k}">
  <div class="wrap">
    <div class="services-head">
      <h2 class="h2">{p['detail_h2']}</h2>
      <ul class="chips">{''.join(f'<li>{c}</li>' for c in p['chips'])}</ul>
    </div>
{arts}  </div>
</section>'''
    # Tarifs (seul bloc nouveau, avec les codes du site)
    rows = ''.join(f'''        <tr><th scope="row">{r[0]}<span>{r[1]}</span></th><td>{r[2]}</td></tr>
''' for r in p['tarifs'])
    tarifs = f'''<section class="tarifs-orion-protect tarifs-{k}" id="tarifs-{k}">
  <div class="wrap">
    <h2 class="h2">{p['tarifs_h2']}</h2>
    <p class="tarifs-intro">{p['tarifs_intro']}</p>
    <table class="tarifs-table">
      <thead><tr><th scope="col">Prestation</th><th scope="col">Prix indicatif</th></tr></thead>
      <tbody>
{rows}      </tbody>
    </table>
    <p class="tarifs-note">Fourchettes indicatives, données à titre d’exemple. Le prix final dépend du véhicule, de son état et du film choisi : il est fixé sur devis gratuit, envoyé sous 24 heures.</p>
    <div class="tarifs-cta"><a class="btn btn-primary" href="#devis-{k}">Demander mon devis gratuit</a></div>
  </div>
</section>'''
    # Déroulé (cartes cyan de l'accueil)
    cards = ''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in p['etapes'])
    etapes = f'''<section class="valeurs-covering-ppf-orion-protect deroule-{k}" id="deroule-{k}">
  <div class="wrap">
    <h2 class="h2">{p['etapes_h2']}</h2>
    <div class="cards">{cards}</div>
  </div>
</section>'''
    # Réalisations (grille de l'accueil, optionnelle)
    works = ''
    if p.get('tiles'):
        tl = ''.join(f'''
      <figure class="tile {c}">
        {img(n, alt, "(max-width: 860px) 100vw, 66vw").replace('decoding="async"', f'decoding="async" style="object-position:{pos}"')}
        <figcaption><strong>{cap}</strong><span>{sub}</span></figcaption>
      </figure>''' for c, n, alt, pos, cap, sub in p['tiles'])
        works = f'''<section class="realisations-covering-ppf-orion-protect realisations-{k}" id="realisations-{k}">
  <div class="wrap">
    <h2 class="h2">{p['works_h2']}</h2>
    <div class="grid">{tl}
    </div>
    <div class="works-more"><a class="btn btn-ghost" href="https://www.instagram.com/orion_protect" target="_blank" rel="noopener">Voir la galerie instagram</a></div>
  </div>
</section>'''
    # FAQ (même composant)
    qs = ''.join(f'      <details class="q"><summary>{q}</summary><p class="a">{a}</p></details>\n' for q, a in p['faq'])
    faq = f'''<section class="faq-ppf-orion-protect faq-{k}" id="faq-{k}">
  <div class="wrap faq-in">
    <div>
      <h2>FAQ</h2>
      <p class="intro">{p['faq_intro']}</p>
    </div>
    <div class="qs">
{qs}    </div>
  </div>
</section>'''
    # Maillage interne : villes desservies (pages locales)
    zones = ''
    if p.get('zones'):
        z = p['zones']
        lis = ''.join(f'<li><span aria-current="page">{t}</span></li>' if h == z['current'] else f'<li><a href="{h}">{t}</a></li>' for h, t in z['links'])
        zones = f'''<section class="zones-ppf-orion-protect zones-{k}" id="zones-{k}">
  <div class="wrap">
    <p class="eyebrow">Zone d’intervention</p>
    <h2 class="h2">{z['h2']}</h2>
    <p class="zones-intro">{z['intro']}</p>
    <ul class="chips zones-list">{lis}</ul>
  </div>
</section>'''
    dv = retag(devis, 'devis-covering-ppf-orion-protect', f'devis-{k}')
    dv = dv.replace(f'value="{p["checkbox"]}">', f'value="{p["checkbox"]}" checked>', 1)
    br = retag(brands, 'films-ppf-covering-orion-protect', f'films-{k}')
    av = retag(avis, 'avis-clients-ppf-covering-orion-protect', f'avis-{k}')
    ca = retag(carte, 'carte-zone-intervention-orion-protect', f'carte-{k}')
    # Données structurées
    lows = [r[3] for r in p['tarifs'] if r[3]]; highs = [r[4] for r in p['tarifs'] if r[4]]
    page_url = URL + p['slug']
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": page_url + "#service", "name": p['service_name'], "serviceType": p['service_type'],
         "description": p['meta_desc'], "url": page_url, "image": URL + f"assets/img/{p['hero_img'][0]}-900.webp",
         "provider": {"@type": "AutomotiveBusiness", "@id": URL + "#business", "name": "Orion Protect", "url": URL, "telephone": "+33676168891"},
         "areaServed": [{"@type": t, "name": n} for t, n in p.get('area', AREA)],
         "offers": {"@type": "AggregateOffer", "priceCurrency": "EUR", "lowPrice": min(lows), "highPrice": max(highs), "offerCount": len(p['tarifs']),
                    "url": page_url + "#tarifs-" + k},
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": p['service_name'], "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": html.unescape(r[0])},
              **({"priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "EUR", "minPrice": r[3], "maxPrice": r[4]}} if r[3] else {})}
             for r in p['tarifs']]}},
        {"@type": "WebPage", "@id": page_url + "#webpage", "url": page_url, "name": p['title'], "inLanguage": "fr-FR",
         "isPartOf": {"@id": URL + "#website"}, "about": {"@id": page_url + "#service"},
         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Accueil", "item": URL},
             {"@type": "ListItem", "position": 2, "name": p.get('crumb', p['service_name']), "item": page_url}]}},
        {"@type": "FAQPage", "@id": page_url + "#faq", "mainEntity": [
            {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in p['faq']]}]}
    ld = json.dumps(graph, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t, d = p['title'], p['meta_desc']
    doc = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#0b0c0e">
<link rel="canonical" href="{page_url}">
{head_links}
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="{URL}assets/img/{p['hero_img'][0]}-900.webp">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
</head>
<body id="top">
{header}
<main>

{hero}

{detail}

{tarifs}

{etapes}
{chr(10) + works + chr(10) if works else ''}
{br}

{dv}

{faq}
{chr(10) + zones + chr(10) if zones else ''}
{av}

{ca}

</main>
{footer}
{scripts}
</body>
</html>
'''
    open(os.path.join(R, p['slug'] + '.html'), 'w', encoding='utf8').write(doc)
    return p['slug']

PAGES = json.load(open(sys.argv[2], encoding='utf8'))
for p in PAGES:
    print(page(p))
