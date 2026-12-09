import math

import pytest
from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.main import app
from app.outils.math import (
    EST_PREMIER_MAX,
    FACTORIELLE_MAX,
    est_premier,
    factorielle,
    pgcd,
    ppcm,
)

client = TestClient(app)


# --- factorielle : fonction ---

def test_factorielle_cas_normal():
    assert factorielle(5) == 120


def test_factorielle_cas_limite():
    assert factorielle(0) == 1


def test_factorielle_valeur_max_autorisee():
    assert factorielle(FACTORIELLE_MAX) == math.factorial(FACTORIELLE_MAX)


def test_factorielle_negatif_leve_erreur():
    with pytest.raises(ValueError):
        factorielle(-1)


def test_factorielle_trop_grand_leve_erreur():
    with pytest.raises(ValueError):
        factorielle(FACTORIELLE_MAX + 1)


# --- factorielle : route ---

def test_route_factorielle_cas_normal():
    reponse = client.get("/factorielle/5")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"n": 5, "resultat": 120},
        "erreur": None,
        "version": VERSION,
    }


def test_route_factorielle_cas_erreur():
    reponse = client.get("/factorielle/-1")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] == "Le nombre doit être positif ou nul."


def test_route_factorielle_grande_valeur_renvoie_400():
    reponse = client.get("/factorielle/5000")
    assert reponse.status_code == 400


# --- est_premier : fonction ---

def test_est_premier_cas_normal():
    assert est_premier(7) is True
    assert est_premier(9) is False


def test_est_premier_cas_limite():
    assert est_premier(0) is False
    assert est_premier(1) is False
    assert est_premier(2) is True


def test_est_premier_negatif_leve_erreur():
    with pytest.raises(ValueError):
        est_premier(-1)


def test_est_premier_trop_grand_leve_erreur():
    with pytest.raises(ValueError):
        est_premier(EST_PREMIER_MAX + 1)


# --- est_premier : route ---

def test_route_est_premier_cas_normal():
    reponse = client.get("/est-premier/7")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"n": 7, "est_premier": True},
        "erreur": None,
        "version": VERSION,
    }


def test_route_est_premier_cas_erreur():
    reponse = client.get("/est-premier/-3")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] == "Le nombre doit être positif ou nul."


# --- pgcd : fonction ---

def test_pgcd_cas_normal():
    assert pgcd(12, 18) == 6
    assert pgcd(7, 13) == 1


def test_pgcd_cas_limite():
    assert pgcd(0, 5) == 5
    assert pgcd(-12, 18) == 6


def test_pgcd_zero_zero_leve_erreur():
    with pytest.raises(ValueError):
        pgcd(0, 0)


# --- pgcd : route ---

def test_route_pgcd_cas_normal():
    reponse = client.get("/pgcd/12/18")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"a": 12, "b": 18, "resultat": 6},
        "erreur": None,
        "version": VERSION,
    }


def test_route_pgcd_cas_erreur():
    reponse = client.get("/pgcd/0/0")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] == "Le PGCD de 0 et 0 n'est pas défini."


# --- ppcm : fonction ---

def test_ppcm_cas_normal():
    assert ppcm(4, 6) == 12
    assert ppcm(3, 7) == 21


def test_ppcm_cas_limite():
    assert ppcm(5, 5) == 5
    assert ppcm(1, 9) == 9


def test_ppcm_zero_ou_negatif_leve_erreur():
    with pytest.raises(ValueError):
        ppcm(0, 5)
    with pytest.raises(ValueError):
        ppcm(-4, 6)


# --- ppcm : route ---

def test_route_ppcm_cas_normal():
    reponse = client.get("/ppcm/4/6")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"a": 4, "b": 6, "resultat": 12},
        "erreur": None,
        "version": VERSION,
    }


def test_route_ppcm_cas_limite():
    reponse = client.get("/ppcm/5/5")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"a": 5, "b": 5, "resultat": 5},
        "erreur": None,
        "version": VERSION,
    }


def test_route_ppcm_cas_erreur():
    reponse = client.get("/ppcm/0/5")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] == "Les nombres doivent être strictement positifs."