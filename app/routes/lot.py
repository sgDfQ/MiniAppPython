import json

from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator

from app.erreurs import erreur_400, reponse
from app.outils.lot import traiter_lot

router = APIRouter(tags=["lot"])

LOT_MAX = 1000


class Lot(BaseModel):
    operation: str
    valeurs: list = Field(max_length=LOT_MAX)

    @field_validator("valeurs")
    @classmethod
    def refuser_non_json(cls, valeurs):
        # NaN, l'infini et le texte mal encodé ne peuvent pas être renvoyés en JSON : ValueError -> 422
        json.dumps(valeurs, allow_nan=False, ensure_ascii=False).encode()
        return valeurs


@router.post("/lot")
def route_lot(corps: Lot):
    try:
        return reponse(traiter_lot(corps.operation, corps.valeurs))
    except ValueError as e:
        raise erreur_400(str(e))
