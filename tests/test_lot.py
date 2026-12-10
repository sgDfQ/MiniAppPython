import pytest
from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.main import app
from app.outils.lot import traiter_lot
from app.routes.lot import LOT_MAX

client = TestClient(app)


#Test pour traiter un lot: Normal, limite (liste vide), erreur
@pytest.mark.parametrize("operation, valeur, attendu", [
    ("factorielle", 5, 120),
    ("compter_mots", "bonjour le monde", 3),
    ("celsius_fahrenheit", 100, 212),
    ("email_valide", "pas-un-email", False),
])
def test_traiter_lot_normal(operation, valeur, attendu):
    # Une operation de chaque module
    assert traiter_lot(operation, [valeur]) == [{"valeur": valeur, "resultat": attendu, "erreur": None}]


def test_traiter_lot_limite():
    # Cas limite : aucune valeur
    assert traiter_lot("factorielle", []) == []


def test_traiter_lot_operation_inconnue_leve_erreur():
    with pytest.raises(ValueError):
        traiter_lot("inconnue", [1])


@pytest.mark.parametrize("valeur", ["abc", 2.5, True, None])
def test_traiter_lot_mauvais_type(valeur):
    # Le mauvais type ne bloque pas la valeur suivante
    resultats = traiter_lot("factorielle", [valeur, 3])
    assert resultats[0]["resultat"] is None
    assert resultats[0]["erreur"] == "Type de valeur invalide pour cette opération"
    assert resultats[1]["resultat"] == 6


#Test Clients: Lot valide, valeur invalide, operation inconnue, corps incomplet.

def test_route_lot_valide():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5]})
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": [
            {"valeur": 3, "resultat": 6, "erreur": None},
            {"valeur": 5, "resultat": 120, "erreur": None},
        ],
        "erreur": None,
        "version": VERSION,
    }


def test_route_lot_valeur_invalide():
    # La valeur -1 a son erreur, les autres gardent leur resultat
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, -1, 5]})
    assert reponse.status_code == 200
    assert reponse.json()["erreur"] is None
    assert reponse.json()["resultat"] == [
        {"valeur": 3, "resultat": 6, "erreur": None},
        {"valeur": -1, "resultat": None, "erreur": "Le nombre doit être positif ou nul."},
        {"valeur": 5, "resultat": 120, "erreur": None},
    ]


def test_route_lot_operation_inconnue():
    reponse = client.post("/lot", json={"operation": "inconnue", "valeurs": [1]})
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert "Opération inconnue" in reponse.json()["erreur"]


def test_route_lot_corps_incomplet():
    # Le modele Pydantic refuse un corps sans valeurs
    reponse = client.post("/lot", json={"operation": "factorielle"})
    assert reponse.status_code == 422
    assert reponse.json()["erreur"] == "Requête invalide"


def test_route_lot_nan():
    # NaN n'est pas du JSON valide -> 422 au lieu d'une erreur 500
    reponse = client.post("/lot", content='{"operation": "celsius_fahrenheit", "valeurs": [NaN, 20]}')
    assert reponse.status_code == 422


def test_route_lot_texte_mal_encode():
    # Caractere Unicode isole, impossible a renvoyer en UTF-8 -> 422
    reponse = client.post("/lot", content=r'{"operation": "compter_mots", "valeurs": ["\ud800 a"]}')
    assert reponse.status_code == 422


def test_route_lot_taille_max():
    # Cas limite : LOT_MAX valeurs acceptees, une de plus -> 422
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3] * LOT_MAX})
    assert reponse.status_code == 200
    assert len(reponse.json()["resultat"]) == LOT_MAX

    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3] * (LOT_MAX + 1)})
    assert reponse.status_code == 422
