<!-- Titre de la PR au format Conventional Commits, par exemple : feat(math): ajoute la route /pgcd -->

## Quoi

<!-- Ce que change cette PR, en quelques points. -->

## Pourquoi

Closes #

## Comment tester

<!-- Les commandes ou les requêtes qui permettent au relecteur de vérifier le changement. -->

```bash
pytest -v
```

## Checklist

- [ ] La PR traite un seul sujet, annoncé dans le titre
- [ ] Les commits suivent le format Conventional Commits
- [ ] Chaque nouvelle fonction a au moins 3 tests : cas normal, cas limite, cas d'erreur
- [ ] `ruff check .` et `pytest` passent en local
- [ ] Le README est à jour si le changement le demande
- [ ] Aucun secret ni fichier inutile (venv, cache, .env)
- [ ] Un relecteur est assigné
