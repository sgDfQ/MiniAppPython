from fastapi import APIRouter

from app.erreurs import erreur_400
from app.outils.math import est_premier, factorielle, pgcd

router = APIRouter(tags=["math"])


@router.get("/factorielle/{n}")
def route_factorielle(n: int):
    try:
        return {"n": n, "resultat": factorielle(n)}
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/est-premier/{n}")
def route_est_premier(n: int):
    try:
        return {"n": n, "est_premier": est_premier(n)}
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    try:
        return {"a": a, "b": b, "resultat": pgcd(a, b)}
    except ValueError as e:
        raise erreur_400(str(e))
