from fastapi import APIRouter

from app.erreurs import erreur_400
from app.outils.texte import compter_voyelles, inverser, palindrome

router = APIRouter(tags=["texte"])


@router.get("/palindrome/{chaine}")
def route_palindrome(chaine: str):
    try:
        return {"chaine": chaine, "est_palindrome": palindrome(chaine)}
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/voyelles/{chaine}")
def route_voyelles(chaine: str):
    try:
        return {"chaine": chaine, "nombre_voyelles": compter_voyelles(chaine)}
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/inverser/{chaine}")
def route_inverser(chaine: str):
    try:
        return {"chaine": chaine, "inverse": inverser(chaine)}
    except ValueError as e:
        raise erreur_400(str(e))
