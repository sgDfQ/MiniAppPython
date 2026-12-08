from fastapi import APIRouter

from app.erreurs import erreur_400, reponse
from app.outils.texte import compter_mots, compter_voyelles, inverser, palindrome

router = APIRouter(tags=["texte"])


@router.get("/palindrome/{chaine}")
def route_palindrome(chaine: str):
    try:
        return reponse({"chaine": chaine, "est_palindrome": palindrome(chaine)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/voyelles/{chaine}")
def route_voyelles(chaine: str):
    try:
        return reponse({"chaine": chaine, "nombre_voyelles": compter_voyelles(chaine)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/inverser/{chaine}")
def route_inverser(chaine: str):
    try:
        return reponse({"chaine": chaine, "inverse": inverser(chaine)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/compter-mots/{texte}")
def route_compter_mots(texte: str):
    try:
        return reponse({"texte": texte, "nombre_mots": compter_mots(texte)})
    except ValueError as e:
        raise erreur_400(str(e))
