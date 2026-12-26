# Atchô

Outil en ligne pour ajouter des motifs à ses propres vêtements. Service local à Québec.

Tout se passe dans le navigateur : aucun compte, aucun serveur, aucune donnée envoyée. Le client télécharge un fichier et le transmet lui-même.

`index.html` est généré : ne pas le modifier à la main. Licences des motifs : voir `LICENCES.md`.

## Coordonnées

Aucune coordonnée n'est écrite dans le code. Elles viennent des variables du dépôt (Settings > Secrets and variables > Actions > Variables) et sont ajoutées à la publication.

| Variable | Contenu |
|---|---|
| `ATCHO_ENTREPRISE` | Nom légal de l'entreprise |
| `ATCHO_NEQ` | Numéro d'entreprise du Québec |
| `ATCHO_ADRESSE` | Adresse légale de l'entreprise |
| `ATCHO_STUDIO` | Adresse du studio, où le client dépose son article. Vide : « On te donne l'adresse quand on confirme ta demande » |
| `ATCHO_COURRIEL` | Courriel qui reçoit les demandes |
| `ATCHO_TELEPHONE` | Téléphone |
| `ATCHO_RESEAU` | Compte de réseau social |
| `ATCHO_REPRESENTANT` | Responsable des renseignements personnels |

Une variable vide n'apparaît pas sur le site. **Une variable remplie est affichée, donc publique** : n'y mettre aucun mot de passe.

Après un changement : Actions > Publier le site > Run workflow. Dans Settings > Pages, la source doit être « GitHub Actions ».
