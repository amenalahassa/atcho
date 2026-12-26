"""Place les coordonnées dans la page au moment de la publication.

Les valeurs viennent des variables du dépôt GitHub, jamais du code. Une variable vide est
simplement absente de la page. Attention : ce qui est affiché sur le site est public.
Usage : python -I remplir.py index.html sortie/index.html
"""
import json, os, sys

CHAMPS = ('ENTREPRISE', 'NEQ', 'ADRESSE', 'STUDIO', 'COURRIEL', 'TELEPHONE', 'RESEAU', 'REPRESENTANT')
VIDE = '<script type="application/json" id="config">{}</script>'

page = open(sys.argv[1], encoding='utf-8').read()
if page.count(VIDE) != 1:
    sys.exit("Arrêt : l'emplacement des coordonnées est introuvable.")
valeurs = {c.lower(): v for c in CHAMPS if (v := ' '.join(os.environ.get('ATCHO_' + c, '').split())[:200])}
for c in CHAMPS:                      # le journal dit ce qui manque, sans montrer les valeurs
    print(('rempli   ' if c.lower() in valeurs else 'manquant ') + 'ATCHO_' + c)
# « < », « > » et « & » sont codés : une valeur ne peut pas sortir de la balise
texte = json.dumps(valeurs, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
os.makedirs(os.path.dirname(sys.argv[2]) or '.', exist_ok=True)
with open(sys.argv[2], 'w', encoding='utf-8', newline='\n') as f:
    f.write(page.replace(VIDE, VIDE.replace('{}', texte)))
