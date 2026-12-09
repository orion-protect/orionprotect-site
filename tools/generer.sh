#!/bin/sh
# Regénère les pages produits, les pages villes et les pages du menu (services, réalisations, contact)
# à partir de public/index.html (en-tête, pied de page, avis, devis, carte…) et des fichiers de contenu.
# Usage, depuis la racine du dépôt :  sh tools/generer.sh
set -e
cd "$(dirname "$0")/.."
python3 tools/contenu_produits.py tools/produits.json
python3 tools/contenu_villes.py tools/villes.json
python3 tools/gen_produits.py public tools/produits.json
python3 tools/gen_produits.py public tools/villes.json
python3 tools/gen_pages_menu.py public
