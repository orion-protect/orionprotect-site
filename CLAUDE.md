# Site Orion Protect (orionprotect.fr)

Site statique d'Orion Protect (PPF, covering et marquage publicitaire en Île-de-France).
Le référencement local est suivi par l'agence. Ces règles servent à ne pas casser ce travail.

## Publication

- Hébergement : Cloudflare Workers (assets statiques), projet `crimson-butterfly-03a3`.
  Seul le dossier `public/` est publié.
- **Toute fusion sur `main` est mise en ligne automatiquement** (Workers Builds, environ 1 minute).
- Travailler sur une branche, puis ouvrir une pull request vers `main`. L'agence valide avant la fusion.
- **Ne jamais envoyer le site depuis le tableau de bord Cloudflare** (« Upload » ou glisser-déposer) :
  cela remplace tout le site par les fichiers envoyés et efface les modifications faites depuis.

## Pages générées : ne pas les modifier à la main

Ces 8 pages sont produites par `tools/gen_produits.py`. Elles reprennent l'en-tête, le pied de page,
le badge et les avis Google, le formulaire de devis, les marques de films et la carte depuis `public/index.html` :

- pages produits de la fiche Google : `pose-film-ppf`, `pose-covering`, `marquage-publicitaire`
  (contenu dans `tools/contenu_produits.py`) ;
- pages villes PPF : `ppf-chelles`, `ppf-gagny`, `ppf-montfermeil`, `ppf-vaires-sur-marne`,
  `ppf-champs-sur-marne` (contenu dans `tools/contenu_villes.py`).

Pour changer leur texte, modifier le fichier de contenu. Après toute modification de ces fichiers
**ou de `public/index.html`** (menu, pied de page, avis, devis…), regénérer :

```sh
sh tools/generer.sh
```

Une modification faite directement dans un de ces fichiers HTML est écrasée à la prochaine génération.

Les pages produits ne sont volontairement liées depuis aucune page du site : elles sont réservées à l'onglet Produits
de la fiche Google. Les pages villes sont liées entre elles et depuis l'accueil (section `zones-ppf-orion-protect`).

## Règles SEO à respecter

- **Adresses sans `.html`** : liens internes en `/a-propos`, `/ppf-gagny`, `/#devis-covering-ppf-orion-protect`…
  (jamais `a-propos.html` ni `index.html#…`). Les balises `canonical` et `og:url` sont aussi sans `.html`.
- **Un seul `<h1>` par page.** Sur l'accueil, le H1 est le petit surtitre
  « Covering, PPF et marquage publicitaire à Paris et en Île-de-France » ; le slogan est un `div.hero-title`.
- **Chaque section a une classe et un id avec mot-clé**, ex. `faq-ppf-orion-protect`,
  `services-covering-ppf-marquage-orion-protect`. Ne pas les renommer : le CSS et les liens en dépendent.
  Une nouvelle section suit la même logique : `<section class="sujet-mot-cle-orion-protect" id="sujet-mot-cle-orion-protect">`.
- **Données structurées JSON-LD** (dans le `<head>`) : à garder cohérentes avec le texte visible.
  Si une question de FAQ, un prix, un horaire ou un téléphone change, le mettre à jour aux deux endroits.
- **Nouvelle page** : l'ajouter à `public/sitemap.xml`, reprendre l'en-tête et le pied de page de `index.html`,
  et lui donner un `<title>`, une `meta description` et une `canonical` uniques.
- Toute image a un texte `alt` descriptif. Les images sont en WebP dans `public/assets/img/`
  (`nom-500.webp`, `nom-900.webp`, éventuellement `nom-1400.webp`).

## Cache du navigateur

Après une modification de `public/assets/style.css` ou `public/assets/main.js`, changer le numéro de version
dans **toutes** les pages (ex. `assets/style.css?v=20261207` → la date du jour), sinon les visiteurs
gardent l'ancienne version. Pour les pages générées, changer `index.html` puis lancer `sh tools/generer.sh`.

## Informations de l'entreprise (fiche Google)

Orion Protect, PPF & Covering. Tél. 06 76 16 88 91, contact@orionprotect.fr.
Zone desservie : Île-de-France (Seine-et-Marne, Seine-Saint-Denis, Val-de-Marne, Essonne). Pas d'adresse publique.
Horaires : du lundi au samedi, 9 h à 18 h. Instagram : @orion_protect.
