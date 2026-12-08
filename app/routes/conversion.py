from fastapi import APIRouter

from app.erreurs import erreur_400, reponse
from app.outils.conversion import (
    celsius_fahrenheit,
    devise_euros,
    euros_devise,
    km_miles,
)

router = APIRouter(tags=["conversion"])


@router.get("/celsius-fahrenheit/{c}")
def route_celsius_fahrenheit(c: float):
    try:
        return reponse({"c": c, "resultat": celsius_fahrenheit(c)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/km-miles/{km}")
def route_km_miles(km: float):
    try:
        return reponse({"km": km, "resultat": km_miles(km)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/euros-devise/{montant}/{devise}")
def route_euros_devise(montant: float, devise: str):
    try:
        return reponse({"montant": montant, "devise": devise.upper(),
                        "resultat": euros_devise(montant, devise)})
    except ValueError as e:
        raise erreur_400(str(e))


@router.get("/devise-euros/{montant}/{devise}")
def route_devise_euros(montant: float, devise: str):
    try:
        return reponse({"montant": montant, "devise": devise.upper(),
                        "resultat": devise_euros(montant, devise)})
    except ValueError as e:
        raise erreur_400(str(e))
