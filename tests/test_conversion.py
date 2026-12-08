import pytest
from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.main import app
from app.outils.conversion import (
    celsius_fahrenheit,
    devise_euros,
    euros_devise,
    km_miles,
)

client = TestClient(app)


# --- celsius_fahrenheit ---

def test_celsius_fahrenheit_de_100():
    assert celsius_fahrenheit(100) == 212


def test_celsius_fahrenheit_de_moins_40():
    assert celsius_fahrenheit(-40) == -40


def test_celsius_fahrenheit_sous_zero_absolu():
    with pytest.raises(ValueError):
        celsius_fahrenheit(-300)


# --- km_miles ---

def test_km_miles_de_10():
    assert round(km_miles(10), 2) == 6.21


def test_km_miles_de_0():
    assert km_miles(0) == 0


def test_km_miles_negatif():
    with pytest.raises(ValueError):
        km_miles(-5)


# --- euros_devise ---

def test_euros_devise_100_en_usd():
    assert euros_devise(100, "USD") == 108


def test_euros_devise_de_0():
    assert euros_devise(0, "GBP") == 0


def test_euros_devise_negatif():
    with pytest.raises(ValueError):
        euros_devise(-10, "USD")


def test_euros_devise_inconnue():
    with pytest.raises(ValueError):
        euros_devise(100, "XYZ")


# --- devise_euros ---

def test_devise_euros_108_usd():
    assert devise_euros(108, "USD") == 100


def test_devise_euros_de_0():
    # Cas limite : 0 dans n'importe quelle devise vaut 0 euro
    assert devise_euros(0, "JPY") == 0


def test_devise_euros_minuscules_et_espaces():
    assert devise_euros(108, "  usd  ") == 100


def test_devise_euros_negatif():
    with pytest.raises(ValueError):
        devise_euros(-10, "USD")


def test_devise_euros_inconnue():
    with pytest.raises(ValueError):
        devise_euros(100, "XYZ")


def test_devise_euros_annule_euros_devise():
    # Aller-retour : 250 euros convertis puis reconvertis redonnent 250 euros
    assert devise_euros(euros_devise(250, "GBP"), "GBP") == 250


# --- valeurs non finies (nan, inf) ---

@pytest.mark.parametrize("valeur", [float("nan"), float("inf"), float("-inf")])
def test_conversions_refusent_valeurs_non_finies(valeur):
    with pytest.raises(ValueError):
        celsius_fahrenheit(valeur)
    with pytest.raises(ValueError):
        km_miles(valeur)
    with pytest.raises(ValueError):
        euros_devise(valeur, "USD")
    with pytest.raises(ValueError):
        devise_euros(valeur, "USD")


# --- routes ---

def test_route_celsius_fahrenheit_ok():
    r = client.get("/celsius-fahrenheit/100")
    assert r.status_code == 200
    assert r.json() == {"resultat": {"c": 100.0, "resultat": 212.0}, "erreur": None, "version": VERSION}


def test_route_celsius_fahrenheit_400():
    r = client.get("/celsius-fahrenheit/-300")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "température sous le zéro absolu (-273.15 °C)"
    assert r.json()["version"] == VERSION


def test_route_km_miles_ok():
    r = client.get("/km-miles/10")
    assert r.status_code == 200
    assert round(r.json()["resultat"]["resultat"], 2) == 6.21
    assert r.json()["erreur"] is None
    assert r.json()["version"] == VERSION


def test_route_km_miles_400():
    r = client.get("/km-miles/-5")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "une distance ne peut pas être négative"


def test_route_euros_devise_ok():
    r = client.get("/euros-devise/100/usd")
    assert r.status_code == 200
    assert r.json() == {
        "resultat": {"montant": 100.0, "devise": "USD", "resultat": 108.0},
        "erreur": None,
        "version": VERSION,
    }


def test_route_euros_devise_400():
    r = client.get("/euros-devise/100/XYZ")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "devise inconnue : XYZ"


def test_route_devise_euros_ok():
    r = client.get("/devise-euros/108/usd")
    assert r.status_code == 200
    assert r.json() == {
        "resultat": {"montant": 108.0, "devise": "USD", "resultat": 100.0},
        "erreur": None,
        "version": VERSION,
    }


def test_route_devise_euros_400():
    r = client.get("/devise-euros/108/XYZ")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "devise inconnue : XYZ"


@pytest.mark.parametrize("url", [
    "/celsius-fahrenheit/nan",
    "/km-miles/inf",
    "/euros-devise/nan/USD",
    "/celsius-fahrenheit/1e308",
    "/euros-devise/1e307/JPY",
    "/devise-euros/nan/USD",
])
def test_routes_non_finies_400(url):
    r = client.get(url)
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None
