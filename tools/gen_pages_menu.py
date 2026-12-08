"""Pages du menu : /services, /realisations et /contact.

Comme gen_produits.py, chaque page reprend ses blocs depuis public/index.html
(en-tête, sections, pied de page) : modifier l'accueil puis relancer `sh tools/generer.sh`.
Le lien du menu de la page courante reçoit aria-current="page".
Usage : python3 tools/gen_pages_menu.py public
"""
import re, json, html, sys, os

R = sys.argv[1]
idx = open(os.path.join(R, 'index.html'), encoding='utf8').read()
URL = 'https://orionprotect.fr/'


def grab(pattern):
    m = re.search(pattern, idx, re.S); assert m, pattern; return m.group(0)


head_links = grab(r'<link rel="icon".*?<link rel="stylesheet"[^>]*>')
header = grab(r'<header class="site-header">.*?</header>')
footer = grab(r'<footer class="site-footer">.*?</footer>')
badge = grab(r'<a class="avis-google-badge".*?</a>')
scripts = grab(r'<script src="assets/main\.js[^"]*" defer></script>')
S = {k: grab(rf'<section class="{k}".*?</section>') for k in (
    'services-covering-ppf-marquage-orion-protect', 'valeurs-covering-ppf-orion-protect',
    'realisations-covering-ppf-orion-protect', 'films-ppf-covering-orion-protect',
    'devis-covering-ppf-orion-protect', 'avis-clients-ppf-covering-orion-protect',
    'zones-ppf-orion-protect', 'carte-zone-intervention-orion-protect')}


def retag(base, new):
    """Garde la classe de style de l'accueil, donne à la section un id propre à la page."""
    return S[base].replace(f'<section class="{base}" id="{base}"', f'<section class="{base} {new}" id="{new}"', 1)


def entete(k, h1, titre, lead):
    return f'''<section class="entete-page-orion-protect entete-{k}" id="entete-{k}">
  <div class="wrap">
    <h1 class="eyebrow">{h1}</h1>
    <p class="lead">{lead}</p>
    {badge}
  </div>
</section>'''


def appel(k):
    return f'''<section class="appel-devis-orion-protect appel-devis-{k}" id="appel-devis-{k}">
  <div class="wrap appel-devis-in">
    <div>
      <h2 class="h2">Un projet pour votre véhicule ?</h2>
      <p>Devis gratuit, réponse sous 24 heures.</p>
    </div>
    <a class="btn btn-primary" href="/contact">Demander un devis</a>
  </div>
</section>'''


PAGES = [
    dict(slug='services', kw='services-ppf-covering-marquage-orion-protect', type='WebPage', crumb='Services',
         title='Services PPF, covering et marquage publicitaire en Île-de-France – Orion Protect',
         desc='Film de protection PPF, covering couleur et marquage publicitaire de véhicules à Paris et en Île-de-France. Particuliers, entreprises et flottes. Devis gratuit sous 24 h.',
         h1='PPF, covering et marquage publicitaire en Île-de-France',
         titre='Nos services',
         lead='Protéger la peinture d’origine, changer de couleur sans repeindre ou habiller vos véhicules professionnels : chaque prestation est réalisée sur mesure.',
         blocs=lambda k: [retag('services-covering-ppf-marquage-orion-protect', f'prestations-{k}'),
                          retag('valeurs-covering-ppf-orion-protect', f'valeurs-{k}'),
                          retag('films-ppf-covering-orion-protect', f'films-{k}'),
                          appel(k)]),
    dict(slug='realisations', kw='realisations-ppf-covering-orion-protect', type='CollectionPage', crumb='Réalisations',
         title='Réalisations PPF et covering en Île-de-France – Orion Protect',
         desc='Porsche, BMW, McLaren, Mercedes, utilitaires : découvrez les véhicules protégés en PPF, passés en covering ou habillés en marquage publicitaire par Orion Protect.',
         h1='Réalisations PPF, covering et marquage publicitaire',
         titre='Nos réalisations',
         lead='De la citadine à la supercar, en passant par les utilitaires et les engins de chantier : un aperçu des véhicules passés par l’atelier.',
         blocs=lambda k: [retag('realisations-covering-ppf-orion-protect', f'galerie-{k}'),
                          retag('avis-clients-ppf-covering-orion-protect', f'avis-{k}'),
                          appel(k)]),
    dict(slug='contact', kw='contact-devis-ppf-covering-orion-protect', type='ContactPage', crumb='Contact',
         title='Contact et devis gratuit PPF, covering et marquage – Orion Protect',
         desc='Demandez votre devis gratuit pour un PPF, un covering ou un marquage publicitaire. Réponse sous 24 h. Intervention à Paris et en Île-de-France, du lundi au samedi de 9 h à 18 h.',
         h1='Contact et devis PPF, covering et marquage publicitaire',
         titre='Demande de devis',
         lead='Décrivez votre véhicule et votre projet : nous vous répondons sous 24 heures avec un devis gratuit.',
         blocs=lambda k: [retag('devis-covering-ppf-orion-protect', f'devis-{k}'),
                          retag('zones-ppf-orion-protect', f'zones-{k}'),
                          retag('carte-zone-intervention-orion-protect', f'carte-{k}')]),
]


def page(p):
    k, url = p['kw'], URL + p['slug']
    hd = header.replace(f'<a href="/{p["slug"]}">', f'<a href="/{p["slug"]}" aria-current="page">', 1)
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": p['type'], "@id": url + "#webpage", "url": url, "name": p['title'], "description": p['desc'],
         "inLanguage": "fr-FR", "isPartOf": {"@id": URL + "#website"}, "about": {"@id": URL + "#business"},
         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Accueil", "item": URL},
             {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": url}]}}]}
    ld = json.dumps(graph, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t, d = p['title'], p['desc']
    body = '\n\n'.join([entete(k, p['h1'], p['titre'], p['lead'])] + p['blocs'](k))
    doc = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#0b0c0e">
<link rel="canonical" href="{url}">
{head_links}
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
</head>
<body id="top">
{hd}
<main>

{body}

</main>
{footer}
{scripts}
</body>
</html>
'''
    assert doc.count('<h1') == 1, p['slug']
    open(os.path.join(R, p['slug'] + '.html'), 'w', encoding='utf8').write(doc)
    return p['slug']


for p in PAGES:
    print(page(p))
