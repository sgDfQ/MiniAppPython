from fastapi import APIRouter
from pydantic import BaseModel

from app.erreurs import erreur_400, reponse
from app.outils.validation import code_postal, email_valide, mdp_robuste, telephone

router = APIRouter(tags=["validation"])


class MotDePasse(BaseModel):
    mdp: str


@router.get("/email-valide/{email}")
def route_email_valide(email: str):
    try:
        return reponse({"email": email, "valide": email_valide(email)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.post("/mdp-robuste")
def route_mdp_robuste(corps: MotDePasse):
    # Le mot de passe arrive dans le corps JSON et n'est jamais renvoyé.
    try:
        return reponse({"valide": mdp_robuste(corps.mdp)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/code-postal/{code}")
def route_code_postal(code: str):
    try:
        return reponse({"code": code, "valide": code_postal(code)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/telephone/{numero}")
def route_telephone(numero: str):
    try:
        return reponse({"numero": numero, "valide": telephone(numero)})
    except ValueError as e:
        raise erreur_400(str(e))
