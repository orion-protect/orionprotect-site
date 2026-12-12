import json, sys
T = lambda lo, hi: f'{lo:,} – {hi:,} €'.replace(',', ' ')

TARIFS = [
  ["Zones exposées", "Seuils de porte, poignées, bas de caisse", T(150, 500), 150, 500],
  ["PPF face avant", "Pare-chocs, capot, ailes, rétroviseurs", T(1200, 2000), 1200, 2000],
  ["PPF intégral, finition brillante, mate ou satinée", "Toutes les pièces peintes du véhicule", T(3500, 6500), 3500, 6500],
  ["Éléments intérieurs", "Carbone, écrans, parties laquées", T(150, 600), 150, 600]]

ALT = {
  "gt3": "Porsche 911 GT3 RS blanche avec PPF complet nacré",
  "glc": "Mercedes GLC en PPF coloré vert mat",
  "supra": "Toyota Supra MK5 jaune avec PPF complet",
  "m3": "BMW M3 Touring avec PPF complet",
  "m2": "BMW M2 CS violette en PPF complet",
  "mclaren": "Aile et jante d’une McLaren 720S protégées par un PPF complet",
  "ppf": "Application d’un film PPF sur le toit d’une Toyota Supra jaune",
}
CAP = {"gt3": ("PORSCHE GT3 RS", "PPF Complet nacré"), "glc": ("Mercedes GLC", "PPF Coloré"),
       "supra": ("Toyota Supra MK5", "PPF Complet"), "m3": ("BMW M3 Touring", "PPF Complet"),
       "m2": ("BMW M2 CS", "PPF Complet"), "mclaren": ("McLaren 720S", "PPF Complet")}

def tiles(a, b, c):
    return [[cls, n, ALT[n], "50% 60%", *CAP[n]] for cls, n in zip(("t-gt3", "t-glc", "t-supra"), (a, b, c))]

VILLES = [
 # ---------------------------------------------------------------- Chelles
 {"ville": "Chelles", "slug": "ppf-chelles", "dep": "Seine-et-Marne", "cp": "77500",
  "title": "PPF Chelles – Pose de film de protection carrosserie | Orion Protect",
  "meta_desc": "Pose de PPF à Chelles (77500) : film de protection carrosserie face avant ou intégral, par un installateur basé à Claye-Souilly, à quelques minutes de Chelles. Prix indicatifs et devis PPF gratuit sous 24 h.",
  "slogan": "Le PPF, posé à Chelles",
  "lead": "Orion Protect est basé à Claye-Souilly, à quelques minutes de Chelles. Nous posons des films de protection carrosserie transparents et auto-cicatrisants pour protéger la peinture de votre voiture contre les gravillons, les rayures et les projections.",
  "hero_img": "ppf",
  "chips": ["PPF face avant", "PPF intégral", "Zones exposées"],
  "a1": {"img": "mclaren", "h3": "PPF face avant ou PPF intégral à Chelles",
         "desc": "Basés à Claye-Souilly, nous sommes à quelques minutes de Chelles pour définir ensemble la protection adaptée : un PPF face avant pour les zones qui prennent les gravillons, ou un PPF intégral pour couvrir toute la peinture de votre voiture."},
  "a2": {"img": "supra", "h3": "Un installateur PPF de proximité",
         "desc": "Chaque pièce est préparée puis recouverte d’un film découpé sur mesure. Le PPF brillant reste quasiment invisible, le PPF mat ou satiné change le rendu tout en protégeant la peinture d’origine."},
  "tarifs_intro": "Prix indicatifs d’une pose de PPF à Chelles selon la surface protégée. Votre devis PPF à Chelles est gratuit et vous est envoyé sous 24 heures.",
  "tiles": tiles("gt3", "glc", "mclaren"),
  "faq_intro": "Les questions que l’on nous pose le plus souvent sur la pose de PPF à Chelles.",
  "faq": [
   ["Quel est le prix d’un PPF à Chelles ?", "À titre indicatif, comptez de 1 200 à 2 000 € pour un PPF face avant et de 3 500 à 6 500 € pour un PPF intégral, en finition brillante, mate ou satinée. Le prix exact dépend du gabarit du véhicule et du film choisi."],
   ["Comment obtenir un devis PPF à Chelles ?", "Remplissez le formulaire de devis de cette page ou appelez le 06 76 16 88 91. Nous vous répondons avec un devis gratuit et détaillé sous 24 heures."],
   ["Pourquoi choisir un installateur PPF proche de Chelles ?", "La proximité facilite les échanges avant la pose et le suivi après. Basé à Claye-Souilly, Orion Protect est à quelques minutes de Chelles, et nous restons disponibles après l’installation pour contrôler la tenue du film."],
   ["PPF face avant ou PPF intégral : que choisir ?", "Le PPF face avant protège les pièces les plus exposées aux gravillons : pare-chocs, capot, ailes et rétroviseurs. Le PPF intégral couvre toutes les pièces peintes, pour une voiture neuve, une sportive ou un véhicule que vous souhaitez garder intact."],
   ["Combien de temps dure un film de protection carrosserie ?", "Un film PPF de qualité dure en moyenne de 5 à 10 ans selon le film, l’exposition au soleil et l’entretien. Les films premium sont garantis par leurs fabricants contre le jaunissement, les fissures et le décollement."]]},
 # ---------------------------------------------------------------- Gagny
 {"ville": "Gagny", "slug": "ppf-gagny", "dep": "Seine-Saint-Denis", "cp": "93220",
  "title": "PPF Gagny – Pose de film de protection carrosserie | Orion Protect",
  "meta_desc": "Pose de PPF à Gagny (93220) : film de protection carrosserie face avant ou intégral contre les gravillons et les rayures. Prix PPF indicatifs et devis gratuit sous 24 h.",
  "slogan": "Votre peinture protégée à Gagny",
  "lead": "Gravillons sur la route, rayures en stationnement, projections : le film de protection carrosserie PPF garde la peinture de votre voiture intacte. Orion Protect intervient à Gagny, à quelques minutes de Chelles.",
  "hero_img": "mclaren",
  "chips": ["PPF face avant", "PPF intégral", "Protection peinture"],
  "a1": {"img": "m2", "h3": "PPF face avant ou PPF intégral à Gagny",
         "desc": "Les trajets quotidiens, notamment sur voie rapide, exposent surtout l’avant du véhicule aux gravillons. Un PPF face avant protège ces zones en priorité ; un PPF intégral couvre toute la carrosserie pour une protection complète."},
  "a2": {"img": "gt3", "h3": "La protection peinture voiture, pièce par pièce",
         "desc": "Le film polyuréthane est découpé sur mesure et posé pièce par pièce. Transparent et auto-cicatrisant, il efface les micro-rayures à la chaleur et conserve l’aspect d’origine de votre peinture."},
  "tarifs_intro": "Prix indicatifs d’une pose de PPF à Gagny selon la surface protégée. Pour un tarif précis, demandez votre devis PPF à Gagny : il est gratuit et envoyé sous 24 heures.",
  "tiles": tiles("mclaren", "m2", "glc"),
  "faq_intro": "Tout ce qu’il faut savoir avant une pose de PPF à Gagny.",
  "faq": [
   ["Quel est le prix d’un PPF à Gagny ?", "Comptez en général de 1 200 à 2 000 € pour un PPF face avant et de 3 500 à 6 500 € pour un PPF intégral, quelle que soit la finition (brillante, mate ou satinée). Le devis tient compte du véhicule et du film choisi."],
   ["Faites-vous des devis PPF à Gagny ?", "Oui. Le devis est gratuit, sans engagement, et vous est envoyé sous 24 heures. Il précise les zones protégées, le film proposé et le prix."],
   ["Le PPF protège-t-il des gravillons sur autoroute ?", "Oui, c’est son rôle principal. Le film absorbe les impacts de gravillons qui écaillent la peinture sur les pare-chocs, le capot et les rétroviseurs, les zones couvertes par un PPF face avant."],
   ["Le PPF se voit-il sur une voiture ?", "Un PPF brillant bien posé est quasiment invisible. Il existe aussi en finition mate ou satinée, qui modifie le rendu de la peinture tout en la protégeant."],
   ["Vous déplacez-vous à Gagny ?", "Oui. Nous intervenons à Gagny et dans toute la Seine-Saint-Denis. Le lieu de pose est défini avec vous lors du devis ; nous pouvons nous déplacer directement sur place, notamment chez les professionnels de l’automobile."]]},
 # ---------------------------------------------------------------- Montfermeil
 {"ville": "Montfermeil", "slug": "ppf-montfermeil", "dep": "Seine-Saint-Denis", "cp": "93370",
  "title": "PPF Montfermeil – Pose de film de protection carrosserie | Orion Protect",
  "meta_desc": "Pose de PPF à Montfermeil (93370) : film de protection carrosserie face avant, intégral ou zones exposées. Prix PPF indicatifs et devis gratuit sous 24 h.",
  "slogan": "Un PPF sur mesure à Montfermeil",
  "lead": "Portières, poignées, seuils et pare-chocs subissent chaque jour frottements et petits chocs. Le film de protection carrosserie PPF les protège sans changer l’aspect de votre voiture. Orion Protect intervient à Montfermeil.",
  "hero_img": "supra",
  "chips": ["Zones exposées", "PPF face avant", "PPF intégral"],
  "a1": {"img": "gt3", "h3": "Zones exposées, face avant ou PPF intégral à Montfermeil",
         "desc": "Une voiture garée en rue prend surtout des rayures sur les portières, les poignées et les bas de caisse. Nous protégeons ces zones exposées, la face avant contre les gravillons, ou toute la carrosserie avec un PPF intégral."},
  "a2": {"img": "mclaren", "h3": "Un installateur PPF à Montfermeil",
         "desc": "Nous vous conseillons sur le film, la finition et les zones à protéger selon l’usage de votre voiture. La pose est réalisée pièce par pièce, avec un contrôle final et un suivi après installation."},
  "tarifs_intro": "Prix indicatifs d’une pose de PPF à Montfermeil, des zones exposées au PPF intégral. Votre devis PPF à Montfermeil est gratuit et vous est envoyé sous 24 heures.",
  "tiles": tiles("supra", "m3", "gt3"),
  "faq_intro": "Les réponses aux questions fréquentes sur le PPF à Montfermeil.",
  "faq": [
   ["Quel est le prix d’un PPF à Montfermeil ?", "Les zones exposées (seuils, poignées, bas de caisse) coûtent en général de 150 à 500 €, un PPF face avant de 1 200 à 2 000 € et un PPF intégral de 3 500 à 6 500 €. Le prix final est fixé sur devis gratuit."],
   ["Peut-on protéger seulement les poignées et les seuils ?", "Oui. C’est une protection ciblée et abordable : le film évite les rayures d’ongles et de clés autour des poignées et l’usure des seuils de porte à la montée et à la descente."],
   ["Le film PPF efface-t-il les rayures ?", "Le PPF est auto-cicatrisant : les micro-rayures de surface du film s’effacent à la chaleur, au soleil ou avec de l’eau chaude. Il protège la peinture en dessous, qui reste intacte."],
   ["Comment demander un devis PPF à Montfermeil ?", "Via le formulaire de cette page ou au 06 76 16 88 91. Nous vous répondons sous 24 heures avec un devis gratuit et sans engagement."],
   ["Le PPF abîme-t-il la peinture lors du retrait ?", "Non. Un film de qualité, posé sur une peinture d’origine en bon état, se retire sans l’abîmer. Il peut être remplacé par un professionnel en fin de vie."]]},
 # ---------------------------------------------------------------- Vaires-sur-Marne
 {"ville": "Vaires-sur-Marne", "slug": "ppf-vaires-sur-marne", "dep": "Seine-et-Marne", "cp": "77360",
  "title": "PPF Vaires-sur-Marne – Film de protection carrosserie | Orion Protect",
  "meta_desc": "Pose de PPF à Vaires-sur-Marne (77360) : film de protection carrosserie pour voiture neuve, en LOA ou LLD. PPF face avant ou intégral, devis gratuit sous 24 h.",
  "slogan": "Gardez votre voiture comme neuve",
  "lead": "Voiture neuve, en LOA ou en LLD : le film de protection carrosserie PPF préserve la peinture d’origine dès la livraison. Orion Protect intervient à Vaires-sur-Marne, juste à côté de Chelles.",
  "hero_img": "gt3",
  "chips": ["Voiture neuve", "PPF face avant", "PPF intégral"],
  "a1": {"img": "supra", "h3": "PPF face avant ou PPF intégral à Vaires-sur-Marne",
         "desc": "Poser un PPF sur une voiture neuve, c’est protéger la peinture avant les premiers impacts. Un PPF face avant couvre les zones qui prennent les gravillons ; un PPF intégral protège l’ensemble de la carrosserie."},
  "a2": {"img": "m3", "h3": "LOA, LLD et revente : une peinture préservée",
         "desc": "En fin de location ou à la revente, l’état de la carrosserie compte. Le PPF limite les éclats et les rayures sur la peinture d’origine, et se retire sans l’abîmer."},
  "tarifs_intro": "Prix indicatifs d’une pose de PPF à Vaires-sur-Marne selon la surface protégée. Demandez votre devis PPF à Vaires-sur-Marne : il est gratuit et envoyé sous 24 heures.",
  "tiles": tiles("m3", "mclaren", "supra"),
  "faq_intro": "Les questions les plus fréquentes sur le PPF à Vaires-sur-Marne.",
  "faq": [
   ["Quel est le prix d’un PPF à Vaires-sur-Marne ?", "À titre indicatif : de 1 200 à 2 000 € pour un PPF face avant et de 3 500 à 6 500 € pour un PPF intégral en finition brillante, mate ou satinée. Nous vous envoyons un devis précis et gratuit sous 24 heures."],
   ["Faut-il poser le PPF dès l’achat de la voiture ?", "C’est le moment idéal : la peinture est encore intacte et le film la protège avant les premiers gravillons. Un PPF peut aussi être posé plus tard, sur une peinture en bon état."],
   ["Le PPF est-il utile pour une voiture en LOA ou en LLD ?", "Oui. Il limite les éclats et les rayures qui peuvent être facturés lors de la restitution du véhicule. Le film se retire ensuite sans abîmer la peinture d’origine."],
   ["Quelle est la durée de vie d’un PPF ?", "En moyenne de 5 à 10 ans selon le film, l’exposition au soleil et l’entretien. Les films premium sont garantis par leurs fabricants contre le jaunissement et le décollement."],
   ["Vous intervenez à Vaires-sur-Marne ?", "Oui, Vaires-sur-Marne est toute proche de Claye-Souilly, où est basé Orion Protect. Nous intervenons dans toute la Seine-et-Marne et pouvons nous déplacer directement sur place, selon le projet."]]},
 # ---------------------------------------------------------------- Champs-sur-Marne
 {"ville": "Champs-sur-Marne", "slug": "ppf-champs-sur-marne", "dep": "Seine-et-Marne", "cp": "77420",
  "title": "PPF Champs-sur-Marne – Film de protection carrosserie | Orion Protect",
  "meta_desc": "Pose de PPF à Champs-sur-Marne (77420) : film de protection carrosserie brillant, mat ou satiné, en face avant ou intégral. Prix indicatifs et devis gratuit sous 24 h.",
  "slogan": "Protéger et sublimer votre voiture",
  "lead": "Un PPF brillant qui se fait oublier, ou un PPF mat ou satiné qui change le rendu de la peinture : le film de protection carrosserie s’adapte à votre voiture. Orion Protect intervient à Champs-sur-Marne.",
  "hero_img": "m2",
  "chips": ["PPF brillant", "PPF mat ou satiné", "PPF intégral"],
  "a1": {"img": "glc", "h3": "Brillant, mat ou satiné : choisir sa finition",
         "desc": "Le PPF brillant conserve l’aspect d’origine de la peinture. Le PPF mat ou satiné lui donne un rendu différent, tout en offrant la même protection contre les gravillons et les rayures."},
  "a2": {"img": "mclaren", "h3": "PPF face avant ou PPF intégral à Champs-sur-Marne",
         "desc": "Pour un usage quotidien, le PPF face avant protège l’essentiel. Pour une sportive ou un véhicule premium, le PPF intégral couvre toutes les pièces peintes, du pare-chocs aux bas de caisse."},
  "tarifs_intro": "Prix indicatifs d’une pose de PPF à Champs-sur-Marne, identiques pour les finitions brillante, mate et satinée. Votre devis PPF à Champs-sur-Marne est gratuit et envoyé sous 24 heures.",
  "tiles": tiles("m2", "gt3", "glc"),
  "faq_intro": "Ce qu’il faut savoir avant de poser un PPF à Champs-sur-Marne.",
  "faq": [
   ["Quel est le prix d’un PPF à Champs-sur-Marne ?", "Comptez de 1 200 à 2 000 € pour un PPF face avant et de 3 500 à 6 500 € pour un PPF intégral. La fourchette est la même en finition brillante, mate ou satinée ; le devis précise le prix pour votre véhicule."],
   ["Un PPF mat peut-il rendre mate une peinture brillante ?", "Oui. Un PPF mat ou satiné posé sur une peinture brillante lui donne un aspect mat ou satiné, tout en la protégeant. Il suffit de retirer le film pour retrouver la peinture d’origine."],
   ["PPF ou covering : quelle différence ?", "Le PPF est un film transparent épais et auto-cicatrisant qui protège la peinture. Le covering est un film vinyle coloré qui sert d’abord à changer la couleur du véhicule."],
   ["Quelles marques de films utilisez-vous ?", "Nous travaillons avec des films certifiés et premium, notamment 3M, Avery, Arlon, Aegis et KPMF, et vous conseillons le film adapté à votre véhicule et à son usage."],
   ["Comment obtenir un devis PPF à Champs-sur-Marne ?", "Remplissez le formulaire de devis ou appelez le 06 76 16 88 91. Le devis est gratuit, sans engagement, et vous est envoyé sous 24 heures."]]},
]

ETAPES = [
  ["Devis & conseils", "Nous définissons avec vous les zones à protéger, la finition et le film adapté à votre véhicule et à son usage."],
  ["Préparation & pose", "La carrosserie est nettoyée et préparée, puis le film est posé pièce par pièce pour un rendu le plus discret possible."],
  ["Contrôle & suivi", "Nous contrôlons la pose avec vous et assurons un suivi après installation pour un résultat fiable et conforme."]]

def build(v):
    V, kw = v["ville"], v["slug"] + "-orion-protect"
    autres = [w for w in VILLES if w is not v]
    links = ", ".join(f'<a href="/{w["slug"]}">PPF {w["ville"]}</a>' for w in autres)
    deps = sorted({w["dep"] for w in VILLES}, key=lambda d: d != v["dep"])
    return {
     "slug": v["slug"], "kw": kw, "checkbox": "PPF",
     "title": v["title"], "meta_desc": v["meta_desc"],
     "service_name": f"PPF {V} – pose de film de protection carrosserie",
     "service_type": "Pose de film de protection carrosserie (PPF)",
     "crumb": f"PPF {V}",
     "area": [["City", V], ["AdministrativeArea", v["dep"]]],
     "h1": f"PPF {V} : pose de film de protection carrosserie", "slogan": v["slogan"], "lead": v["lead"],
     "hero_img": [v["hero_img"], ALT[v["hero_img"]]],
     "detail_h2": f"Pose de PPF à {V}", "chips": v["chips"],
     "articles": [
      {"id": f"ppf-voiture-{v['slug'][4:]}-orion-protect", "img": [v["a1"]["img"], ALT[v["a1"]["img"]]], "eyebrow": f"PPF voiture à {V}",
       "h3": v["a1"]["h3"], "desc": v["a1"]["desc"],
       "list": [f"PPF face avant à {V} — pare-chocs, capot, ailes, rétroviseurs", "PPF intégral — toutes les pièces peintes", "Zones exposées — seuils, poignées, bas de caisse"],
       "tags": ["Brillant", "Mat", "Satin"]},
      {"id": f"film-protection-carrosserie-{v['slug'][4:]}-orion-protect", "img": [v["a2"]["img"], ALT[v["a2"]["img"]]], "eyebrow": f"Film de protection carrosserie à {V}",
       "h3": v["a2"]["h3"], "desc": v["a2"]["desc"],
       "list": ["Films certifiés et premium garantis", "Conseils sur la finition et le niveau de protection", "Suivi après la pose"],
       "tags": ["3M", "Avery", "Arlon", "Aegis", "KPMF"]}],
     "tarifs_h2": f"Prix PPF à {V}", "tarifs_intro": v["tarifs_intro"], "tarifs": TARIFS,
     "etapes_h2": f"Votre devis PPF à {V} en 3 étapes", "etapes": ETAPES,
     "works_h2": "Réalisations PPF", "tiles": v["tiles"],
     "faq_intro": v["faq_intro"], "faq": v["faq"],
     "zones": {
      "h2": f"PPF en {deps[0]} et en {deps[1]}",
      "intro": ((f'Installateur PPF à {V}, Orion Protect intervient aussi dans les villes voisines : {links}. ' if V == "Chelles" else
                 f'Installateur PPF à {V}, Orion Protect est basé à Claye-Souilly et intervient aussi dans les villes voisines : {links}. ') +
                f'Pour la protection peinture voiture à {V}, nous vous conseillons le film et la finition adaptés à votre véhicule et à son usage. '
                f'Nous réalisons aussi le <a href="/#services-covering-ppf-marquage-orion-protect">covering et le marquage publicitaire</a> de véhicules partout en Île-de-France. '
                f'<a href="/a-propos">Découvrez qui nous sommes</a>.'),
      "links": [[f'/{w["slug"]}', f'PPF {w["ville"]}'] for w in VILLES], "current": f'/{v["slug"]}'},
    }

json.dump([build(v) for v in VILLES], open(sys.argv[1], "w", encoding="utf8"), ensure_ascii=False, indent=1)
