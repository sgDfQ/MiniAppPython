import json

from fastapi import APIRouter
from pydantic import BaseModel, field_validator

from app.erreurs import erreur_400, reponse
from app.outils.lot import traiter_lot

router = APIRouter(tags=["lot"])


class Lot(BaseModel):
    operation: str
    valeurs: list

    @field_validator("valeurs")
    @classmethod
    def refuser_nan(cls, valeurs):
        # NaN et l'infini ne peuvent pas être renvoyés en JSON : ValueError -> 422
        json.dumps(valeurs, allow_nan=False)
        return valeurs


@router.post("/lot")
def route_lot(corps: Lot):
    try:
        return reponse(traiter_lot(corps.operation, corps.valeurs))
    except ValueError as e:
        raise erreur_400(str(e))
