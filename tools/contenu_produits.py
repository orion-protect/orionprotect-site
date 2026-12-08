import json, sys
T = lambda lo, hi: f'{lo:,} – {hi:,} €'.replace(',', ' ')
PPF = {
 "slug": "pose-film-ppf", "kw": "pose-film-ppf-orion-protect", "checkbox": "PPF",
 "title": "Pose de film PPF à Paris et en Île-de-France | Orion Protect",
 "meta_desc": "Pose de film de protection PPF à Paris et en Île-de-France : face avant, carrosserie complète, finitions brillante, satinée ou colorée. Tarifs indicatifs et devis gratuit sous 24 h.",
 "service_name": "Pose de film de protection PPF", "service_type": "Pose de film de protection carrosserie (PPF)",
 "h1": "Pose de film PPF à Paris et en Île-de-France", "slogan": "Protéger la peinture d’origine",
 "lead": "Film polyuréthane transparent et auto-cicatrisant contre les gravillons, rayures et projections. Face avant, carrosserie complète ou zones exposées, pour particuliers et professionnels.",
 "hero_img": ["ppf", "Application d’un film PPF sur le toit d’une Toyota Supra jaune"],
 "detail_h2": "La pose de film PPF", "chips": ["Face avant", "Carrosserie complète", "Zones exposées"],
 "articles": [
  {"id": "ppf-carrosserie-orion-protect", "img": ["mclaren", "Aile et jante d’une McLaren 720S protégées par un PPF complet"], "eyebrow": "PPF - Film de protection",
   "h3": "Face avant ou carrosserie complète", "desc": "Le film PPF est découpé et posé pièce par pièce sur la peinture d’origine. Il reste quasiment invisible et protège durablement la carrosserie contre les impacts du quotidien.",
   "list": ["Face avant — pare-chocs, capot, ailes, rétroviseurs", "Carrosserie complète", "Zones exposées — seuils, poignées, bas de caisse"], "tags": ["Brillant", "Satin", "Coloré"]},
  {"id": "ppf-finitions-orion-protect", "img": ["supra", "Toyota Supra MK5 jaune en atelier pendant la pose d’un PPF complet"], "eyebrow": "Finitions",
   "h3": "Brillant, satiné ou coloré", "desc": "Le PPF brillant conserve l’aspect d’origine de la peinture. Le PPF satiné ou coloré protège tout en changeant le rendu du véhicule, avec la résistance d’un film de protection.",
   "list": ["Films certifiés et premium garantis", "Conseils sur la finition et le niveau de protection", "Suivi après la pose"], "tags": ["3M", "Avery", "Arlon", "Aegis", "KPMF"]}],
 "tarifs_h2": "Tarifs PPF", "tarifs_intro": "Prix indicatifs d’une pose de film PPF selon la surface protégée.",
 "tarifs": [
  ["Zones exposées", "Seuils de porte, poignées, bas de caisse", T(150, 500), 150, 500],
  ["Face avant", "Pare-chocs, capot, ailes, rétroviseurs", T(1200, 2000), 1200, 2000],
  ["Carrosserie complète, finition brillante, mate ou satinée", "Toutes les pièces peintes du véhicule", T(3500, 6500), 3500, 6500],
  ["Éléments intérieurs", "Carbone, écrans, parties laquées", T(150, 600), 150, 600]],
 "etapes_h2": "Comment se déroule la pose", "etapes": [
  ["Devis & conseils", "Nous définissons avec vous les zones à protéger, la finition et le film adapté à votre véhicule et à son usage."],
  ["Préparation & pose", "La carrosserie est nettoyée et préparée, puis le film est posé pièce par pièce pour un rendu le plus discret possible."],
  ["Contrôle & suivi", "Nous contrôlons la pose avec vous et assurons un suivi après installation pour un résultat fiable et conforme."]],
 "works_h2": "Réalisations PPF", "tiles": [
  ["t-gt3", "gt3", "Porsche 911 GT3 RS blanche avec PPF complet nacré", "50% 62%", "PORSCHE GT3 RS", "PPF Complet nacré"],
  ["t-glc", "glc", "Mercedes GLC en PPF coloré vert mat", "50% 62%", "Mercedes GLC", "PPF Coloré"],
  ["t-supra", "m2", "BMW M2 CS violette en PPF complet", "50% 60%", "BMW M2 CS", "PPF Complet"]],
 "faq_intro": "Les questions que l’on nous pose le plus souvent sur la pose de film de protection PPF.",
 "faq": [
  ["C’est quoi un PPF sur une voiture ?", "Le PPF (Paint Protection Film) est un film transparent en polyuréthane, d’environ 150 à 200 microns d’épaisseur, posé sur la carrosserie. Il protège la peinture d’origine contre les gravillons, les rayures, les projections et les UV, et ses micro-rayures s’effacent à la chaleur grâce à son effet auto-cicatrisant."],
  ["Quelles zones faut-il protéger en priorité ?", "La face avant est la plus exposée aux gravillons : pare-chocs, capot, ailes et rétroviseurs. Les seuils de porte, les poignées et les bas de caisse subissent aussi beaucoup de frottements. Une protection complète couvre toutes les pièces peintes."],
  ["Le film PPF se voit-il sur la carrosserie ?", "Un PPF brillant est quasiment invisible et conserve l’aspect d’origine de la peinture. Il existe aussi en finition satinée ou colorée si vous souhaitez changer le rendu de votre véhicule."],
  ["Quel est le prix d’une pose de PPF ?", "À titre indicatif, comptez en général de 1 200 à 2 000 € pour une face avant et de 3 500 à 6 500 € pour une carrosserie complète, en finition brillante, mate ou satinée. Le prix exact dépend du véhicule et du film : nous vous envoyons un devis gratuit sous 24 heures."],
  ["Quelle est la durée de vie d’un film PPF ?", "Un film PPF de qualité dure en moyenne de 5 à 10 ans, selon le film, l’exposition au soleil et l’entretien. Les films premium sont garantis par leurs fabricants contre le jaunissement, les fissures et le décollement."],
  ["Pouvez-vous intervenir sur place ?", "Oui. Nous intervenons à Paris et en Île-de-France et pouvons nous déplacer directement sur place, notamment chez les professionnels de l’automobile. Les déplacements hors Île-de-France sont possibles sur devis."]]}
COV = {
 "slug": "pose-covering", "kw": "pose-covering-orion-protect", "checkbox": "Covering",
 "title": "Pose de covering voiture à Paris et en Île-de-France | Orion Protect",
 "meta_desc": "Covering voiture à Paris et en Île-de-France : covering intégral ou partiel, déchromage, finitions brillante, mate, satinée ou design imprimé. Tarifs indicatifs et devis gratuit.",
 "service_name": "Pose de covering automobile", "service_type": "Covering automobile (film vinyle)",
 "h1": "Pose de covering à Paris et en Île-de-France", "slogan": "Changer la couleur sans repeindre",
 "lead": "Un film vinyle posé sur la carrosserie d’origine, réversible, qui préserve la peinture. Covering intégral, covering partiel ou déchromage, pour particuliers, entreprises et flottes.",
 "hero_img": ["covering", "Volkswagen Transporter en covering design imprimé"],
 "detail_h2": "La pose de covering", "chips": ["Covering intégral", "Covering partiel", "Déchromage"],
 "articles": [
  {"id": "covering-integral-partiel-orion-protect", "img": ["p911", "Deux Porsche 911 classiques en covering partiel"], "eyebrow": "Covering",
   "h3": "Intégral, partiel ou déchromage", "desc": "Le covering change la couleur de tout le véhicule ou seulement de certains éléments. Le film se retire sans abîmer la peinture d’origine, qui reste protégée dessous.",
   "list": ["Covering intégral", "Covering partiel — toit, capot, rétroviseurs", "Déchromage"], "tags": ["Brillant", "Mat", "Satin", "Design imprimé"]},
  {"id": "covering-design-imprime-orion-protect", "img": ["cx210e", "Pelleteuse CX210E en covering design imprimé"], "eyebrow": "Design imprimé",
   "h3": "Un covering à votre image", "desc": "Au-delà des teintes unies, le covering en design imprimé permet de personnaliser entièrement un véhicule, une moto ou un engin professionnel.",
   "list": ["Accompagnement dans le choix des teintes et finitions", "Films certifiés et premium garantis", "Suivi après la pose"], "tags": ["3M", "Avery", "Arlon", "KPMF"]}],
 "tarifs_h2": "Tarifs covering", "tarifs_intro": "Prix indicatifs d’un covering selon le véhicule et la surface couverte.",
 "tarifs": [
  ["Rétroviseurs", "Covering partiel", T(100, 250), 100, 250],
  ["Toit ou capot", "Covering partiel", T(250, 500), 250, 500],
  ["Déchromage", "Entourages de vitres, calandre, logos", T(300, 900), 300, 900],
  ["Covering intégral, citadine", "Changement de couleur complet", T(2000, 2600), 2000, 2600],
  ["Covering intégral, berline ou SUV", "Changement de couleur complet", T(2600, 3400), 2600, 3400],
  ["Covering intégral, grand SUV ou sportive", "Changement de couleur complet", T(3200, 4000), 3200, 4000],
  ["Design imprimé", "Visuel personnalisé", "Sur devis", None, None]],
 "etapes_h2": "Comment se déroule le covering", "etapes": [
  ["Choix de la teinte", "Nous vous guidons dans le choix des teintes, des finitions et des éléments à couvrir pour obtenir exactement le rendu voulu."],
  ["Préparation & pose", "La carrosserie est nettoyée et préparée, certaines pièces sont démontées si nécessaire pour un film parfaitement tiré."],
  ["Contrôle & suivi", "Nous vérifions la pose avec vous et assurons un suivi après installation pour un résultat fiable et durable."]],
 "faq_intro": "Les questions que l’on nous pose le plus souvent sur le covering de voiture.",
 "faq": [
  ["Le covering abîme-t-il la peinture ?", "Non. Le covering est réversible et préserve la peinture d’origine de votre véhicule, qui reste protégée sous le film."],
  ["Peut-on revenir à la couleur d’origine ?", "Oui. Le film vinyle se retire, et le véhicule retrouve sa couleur d’origine. C’est l’un des grands avantages du covering par rapport à une peinture."],
  ["Quelles finitions proposez-vous ?", "Le covering existe en finition brillante, mate, satinée ou en design imprimé. Le déchromage permet aussi de passer les éléments chromés en noir ou dans une autre teinte."],
  ["Quel est le prix d’un covering de voiture ?", "Le prix d’un covering intégral se situe en général entre 2 000 et 4 000 € selon la taille du véhicule et la finition. Un covering partiel, comme le toit ou les rétroviseurs, coûte beaucoup moins cher. Chaque projet fait l’objet d’un devis gratuit."],
  ["Quelle est la durée de vie d’un covering ?", "Un covering bien posé dure en général de 3 à 7 ans, selon la qualité du film, la finition, l’exposition aux UV et l’entretien."],
  ["Comment entretenir un véhicule covering ?", "Un lavage à la main avec un produit doux est recommandé. Évitez les rouleaux et gardez le nettoyeur haute pression à distance du film pour prolonger sa durée de vie."]]}
MAR = {
 "slug": "marquage-publicitaire", "kw": "marquage-publicitaire-orion-protect", "checkbox": "Publicitaire",
 "title": "Marquage publicitaire de véhicules en Île-de-France | Orion Protect",
 "meta_desc": "Marquage publicitaire d’utilitaires, de véhicules de société et de flottes à Paris et en Île-de-France : lettrage, logo adhésif, covering publicitaire. Tarifs indicatifs et devis gratuit.",
 "service_name": "Marquage publicitaire de véhicules", "service_type": "Marquage publicitaire et habillage de véhicules",
 "h1": "Marquage publicitaire à Paris et en Île-de-France", "slogan": "Votre entreprise sur la route",
 "lead": "Pose de marquage pour utilitaire, véhicule de société et flottes : lettrage, logo adhésif ou covering publicitaire complet, avec intervention possible directement dans vos locaux.",
 "hero_img": ["marquage", "Utilitaire Lenormant avec marquage publicitaire complet"],
 "detail_h2": "Le marquage publicitaire", "chips": ["Lettrage", "Covering publicitaire", "Flottes"],
 "articles": [
  {"id": "marquage-vehicules-orion-protect", "img": None, "eyebrow": "Marquage publicitaire",
   "h3": "Du lettrage au covering complet", "desc": "Le marquage transforme vos véhicules en support de communication visible tous les jours sur la route, de la simple identification au covering publicitaire intégral.",
   "list": ["Lettrage et logo adhésif", "Covering publicitaire complet", "Habillage de flotte"]},
  {"id": "marquage-engins-flottes-orion-protect", "img": ["cx210e", "Pelleteuse CX210E en covering design imprimé"], "eyebrow": "Professionnels",
   "h3": "Utilitaires, flottes et engins", "desc": "Nous intervenons pour les entreprises sur un véhicule ou sur toute une flotte, et pouvons nous déplacer directement dans vos locaux avec notre équipement.",
   "list": ["Intervention sur site", "Conseils sur la mise en valeur de votre identité", "Suivi après la pose"]}],
 "tarifs_h2": "Tarifs marquage", "tarifs_intro": "Prix indicatifs d’un marquage publicitaire par véhicule.",
 "tarifs": [
  ["Lettrage et logo adhésif", "Portes et hayon : logo, activité, coordonnées", T(250, 700), 250, 700],
  ["Marquage partiel d’utilitaire", "Flancs et arrière du véhicule", T(600, 1500), 600, 1500],
  ["Covering publicitaire complet", "Utilitaire entièrement habillé", T(2000, 4500), 2000, 4500],
  ["Habillage de flotte", "Plusieurs véhicules", "Sur devis", None, None]],
 "etapes_h2": "Comment se déroule le marquage", "etapes": [
  ["Brief & devis", "Nous étudions vos véhicules, votre logo et vos supports pour définir le marquage le plus lisible et le plus adapté."],
  ["Pose sur site", "La pose peut se faire directement dans vos locaux, sur un véhicule ou sur toute la flotte, pour limiter l’immobilisation."],
  ["Contrôle & suivi", "Nous contrôlons chaque véhicule avec vous et assurons un suivi après installation."]],
 "faq_intro": "Les questions que l’on nous pose le plus souvent sur le marquage publicitaire de véhicules.",
 "faq": [
  ["Quels véhicules pouvez-vous marquer ?", "Utilitaires, véhicules de société, véhicules de flotte et engins professionnels. Nous intervenons sur un seul véhicule ou sur l’ensemble d’une flotte."],
  ["Pouvez-vous intervenir dans nos locaux ?", "Oui. Nous pouvons nous déplacer directement sur site avec notre équipement, à Paris et en Île-de-France. Les déplacements hors Île-de-France sont possibles sur devis."],
  ["Quel est le prix d’un marquage publicitaire ?", "À titre indicatif, comptez en général de 250 à 700 € pour un lettrage avec logo et de 2 000 à 4 500 € pour un covering publicitaire complet d’utilitaire. Pour une flotte, le tarif est établi sur devis gratuit."],
  ["Le marquage abîme-t-il la peinture ?", "Non. Le marquage adhésif se retire sans abîmer la peinture d’origine, par exemple lors de la revente du véhicule ou d’un changement d’identité visuelle."],
  ["Faut-il fournir un logo ou une maquette ?", "Nous travaillons à partir de votre logo et de votre identité visuelle, et vous conseillons sur la mise en valeur de vos informations sur le véhicule."]]}
json.dump([PPF, COV, MAR], open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False)
