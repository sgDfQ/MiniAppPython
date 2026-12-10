# MiniAppPython

[![CI](https://github.com/sgDfQ/MiniAppPython/actions/workflows/ci.yml/badge.svg)](https://github.com/sgDfQ/MiniAppPython/actions/workflows/ci.yml)

Mini API FastAPI qui expose de petits outils (calculs, traitement de texte, conversions et validations), chacun accessible par une route HTTP.

## Sommaire

- [Installation](#installation)
- [Lancement](#lancement)
- [Utilisation](#utilisation)
- [Tests](#tests)
- [Déploiement](#déploiement)
- [Structure du dépôt](#structure-du-dépôt)
- [Contribuer](#contribuer)
- [Équipe](#équipe)

## Installation

Prérequis : Python 3.12 et Git.

```bash
git clone https://github.com/sgDfQ/MiniAppPython.git
cd MiniAppPython
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement

### En local

```bash
uvicorn app.main:app --reload
```

### Avec Docker

Sans installer Python, avec l'image publiée sur ghcr.io :

```bash
docker run -p 8000:8000 ghcr.io/sgdfq/miniapppython:v1.3.0
```

Ou en construisant l'image depuis le dépôt :

```bash
docker build -t miniapppython .
docker run -p 8000:8000 miniapppython
```

Dans les deux cas, l'API est alors disponible sur http://localhost:8000.
La documentation interactive générée par FastAPI est sur http://localhost:8000/docs : chaque route peut y être testée depuis le navigateur.

## Utilisation

Les routes sont en `GET`, sauf `/mdp-robuste` qui est en `POST` : un mot de passe ne doit jamais apparaître dans une URL (logs du serveur, historique du navigateur, monitoring), il est donc envoyé dans le corps JSON de la requête. `/lot` est aussi en `POST`, car elle reçoit une liste de valeurs.

Toutes les réponses, erreurs comprises, ont le même format :

```json
{"resultat": ..., "erreur": null, "version": "1.3.0"}
```

En cas d'erreur, `resultat` vaut `null` et `erreur` contient le message ; le code HTTP reste le bon. Une requête mal formée (entrée hors du domaine accepté, paramètre vide…) renvoie une erreur **400**, une route inconnue une **404**, et un paramètre du mauvais type ou un corps JSON incomplet une **422** avec le message générique `"Requête invalide"`. Les routes de validation répondent à la question « cette valeur est-elle valide ? » : une valeur invalide n'est pas une erreur, elles renvoient **200** avec `"valide": false`.

### Routes disponibles

| Module | Route | Description |
|---|---|---|
| Commun | `/sante` | État de l'API |
| math | `/factorielle/{n}` | Factorielle de `n` (entier positif ou nul) |
| math | `/est-premier/{n}` | Indique si `n` est un nombre premier |
| math | `/pgcd/{a}/{b}` | Plus grand commun diviseur de `a` et `b` |
| math | `/ppcm/{a}/{b}` | Plus petit commun multiple de `a` et `b` |
| texte | `/palindrome/{chaine}` | Indique si la chaîne est un palindrome (lettres uniquement) |
| texte | `/voyelles/{chaine}` | Nombre de voyelles de la chaîne |
| texte | `/inverser/{chaine}` | Chaîne inversée (texte sans chiffres) |
| texte | `/compter-mots/{texte}` | Nombre de mots du texte |
| conversion | `/celsius-fahrenheit/{c}` | Degrés Celsius en Fahrenheit (pas sous −273,15 °C) |
| conversion | `/km-miles/{km}` | Kilomètres en miles (distance positive) |
| conversion | `/euros-devise/{montant}/{devise}` | Euros vers `USD`, `GBP`, `JPY` ou `CHF` (taux fixes) |
| conversion | `/devise-euros/{montant}/{devise}` | `USD`, `GBP`, `JPY` ou `CHF` vers euros (conversion inverse) |
| validation | `/email-valide/{email}` | Vérifie le format d'une adresse email |
| validation | `POST /mdp-robuste` | Corps `{"mdp": "..."}` : 8 caractères minimum, avec majuscule, minuscule et chiffre |
| validation | `/code-postal/{code}` | Code postal français à 5 chiffres |
| validation | `/telephone/{numero}` | Numéro français : 10 chiffres commençant par 0, ou `+33` (espaces, points et tirets acceptés) |
| lot | `POST /lot` | Corps `{"operation": "...", "valeurs": [...]}` : applique `factorielle`, `compter_mots`, `celsius_fahrenheit` ou `email_valide` à chaque valeur (1000 maximum) |

### Exemples de requêtes

Avec l'API lancée en local :

```bash
curl http://localhost:8000/sante
# {"resultat":{"statut":"ok"},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/factorielle/5
# {"resultat":{"n":5,"resultat":120},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/pgcd/12/18
# {"resultat":{"a":12,"b":18,"resultat":6},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/ppcm/12/18
# {"resultat":{"a":12,"b":18,"resultat":36},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/inverser/python
# {"resultat":{"chaine":"python","inverse":"nohtyp"},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/euros-devise/100/usd
# {"resultat":{"montant":100.0,"devise":"USD","resultat":108.0},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/devise-euros/108/usd
# {"resultat":{"montant":108.0,"devise":"USD","resultat":100.0},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/code-postal/75001
# {"resultat":{"code":"75001","valide":true},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/code-postal/abcde
# {"resultat":{"code":"abcde","valide":false},"erreur":null,"version":"1.3.0"}

curl http://localhost:8000/telephone/0612345678
# {"resultat":{"numero":"0612345678","valide":true},"erreur":null,"version":"1.3.0"}

curl -X POST http://localhost:8000/mdp-robuste \
     -H "Content-Type: application/json" \
     -d '{"mdp": "Abcdefg1"}'
# {"resultat":{"valide":true},"erreur":null,"version":"1.3.0"}

curl -X POST http://localhost:8000/lot \
     -H "Content-Type: application/json" \
     -d '{"operation": "factorielle", "valeurs": [3, -1]}'
# {"resultat":[{"valeur":3,"resultat":6,"erreur":null},{"valeur":-1,"resultat":null,"erreur":"Le nombre doit être positif ou nul."}],"erreur":null,"version":"1.3.0"}
```

Exemple d'erreur :

```bash
curl http://localhost:8000/factorielle/-1
# HTTP 400 : {"resultat":null,"erreur":"Le nombre doit être positif ou nul.","version":"1.3.0"}
```

## Tests

Les tests utilisent `pytest` et le client de test de FastAPI. Chaque fonction est couverte par au moins trois cas : normal, limite et erreur.

```bash
pytest -v                                   # lancer tous les tests
pytest tests/test_math.py                   # un seul module
pytest --cov=app --cov-fail-under=80        # avec la couverture (80 % minimum)
ruff check .                                # vérifier le style
```

Le workflow [CI](.github/workflows/ci.yml) lance `ruff` puis `pytest` avec la couverture à chaque push et à chaque pull request. Une pull request ne peut pas être fusionnée si la CI est rouge.

## Déploiement

À chaque tag de version (`v*`), le workflow [Deploy](.github/workflows/deploy.yml) relance les tests puis construit l'image Docker et la publie sur [ghcr.io](https://github.com/sgDfQ/MiniAppPython/pkgs/container/miniapppython), avec le numéro de version et `latest`.

```bash
git tag v1.3.0
git push origin v1.3.0
```

## Structure du dépôt

```
MiniAppPython/
├── .github/
│   ├── pull_request_template.md   modèle de pull request
│   └── workflows/
│       ├── ci.yml             intégration continue (ruff + pytest + couverture)
│       └── deploy.yml         publication de l'image Docker au tag de version
├── app/
│   ├── main.py                création de l'app, /sante et inclusion des routeurs
│   ├── erreurs.py             format de réponse commun et erreur 400 partagée
│   ├── routes/                un routeur (APIRouter) par module
│   │   ├── math.py
│   │   ├── texte.py
│   │   ├── conversion.py
│   │   ├── validation.py
│   │   └── lot.py
│   └── outils/                fonctions métier et contrôles d'entrée, un fichier par module
│       ├── math.py
│       ├── texte.py
│       ├── conversion.py
│       ├── validation.py
│       └── lot.py
├── tests/                     un fichier de test par module, plus test_sante.py et test_reponse.py
├── Dockerfile                 image Docker de l'API
├── LICENSE                    licence MIT
├── requirements.txt
└── README.md
```

## Contribuer

Le projet suit le **GitHub Flow** : `main` est toujours fonctionnelle, personne ne pousse directement dessus.

1. **Une tâche = une issue**, assignée à la personne qui s'en charge.
2. **Une branche par issue**, créée depuis `main` à jour, nommée `type/numéro-description` :

   ```bash
   git switch main
   git pull
   git switch -c feat/12-mdp-robuste
   ```

3. **Des commits atomiques** au format [Conventional Commits](https://www.conventionalcommits.org/fr/) :

   ```
   feat(validation): ajoute mdp_robuste
   fix(math): renvoie 400 si n est négatif
   test(texte): couvre le cas d'une chaîne vide
   docs(readme): détaille l'installation
   ```

   Types utilisés : `feat`, `fix`, `test`, `docs`, `refactor`, `ci`, `chore`.

4. **Une pull request vers `main`**, liée à son issue (`Closes #12`), avec la CI verte et au moins une approbation d'un autre membre de l'équipe.
5. En cas de conflit : `git pull origin main` dans sa branche, résoudre, relancer `pytest`, puis pousser.

## Équipe

| Membre | Module | Contributions |
|---|---|---|
| [@NoeChv-n](https://github.com/NoeChv-n) | validation | Socle du projet (`/sante`, `erreurs.py`, dépendances), workflow CI, `email_valide`, `mdp_robuste`, `code_postal`, `telephone` |
| [@sgDfQ](https://github.com/sgDfQ) | texte | `palindrome`, `compter_voyelles`, `inverser`, `compter_mots`, `traiter_lot` |
| [@franksamba-data](https://github.com/franksamba-data) | math | `factorielle`, `est_premier`, `pgcd`, `ppcm` |
| [@adamfogiel](https://github.com/adamfogiel) | conversion | `celsius_fahrenheit`, `km_miles`, `euros_devise`, `devise_euros` |

Le détail des contributions est visible dans l'onglet [Pull requests](https://github.com/sgDfQ/MiniAppPython/pulls?q=is%3Apr) et avec `git shortlog -sn --all`.

## Licence

Projet distribué sous licence MIT : voir le fichier [LICENSE](LICENSE).
