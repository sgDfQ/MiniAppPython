from fastapi.testclient import TestClient

from app.erreurs import VERSION, reponse
from app.main import app

client = TestClient(app)


def test_reponse_normal():
    assert reponse({"n": 5}) == {"resultat": {"n": 5}, "erreur": None, "version": VERSION}


def test_reponse_limite():
    # Résultat falsy (0) : il doit rester dans resultat, pas devenir None
    assert reponse(0) == {"resultat": 0, "erreur": None, "version": VERSION}


def test_reponse_erreur():
    assert reponse(erreur="Oups") == {"resultat": None, "erreur": "Oups", "version": VERSION}


def test_route_erreur_400_format():
    r = client.get("/palindrome/123")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["version"] == VERSION


def test_route_inconnue_404_format():
    r = client.get("/route-inexistante")
    assert r.status_code == 404
    assert r.json() == {"resultat": None, "erreur": "Not Found", "version": VERSION}


def test_erreur_422_format():
    # Paramètre du mauvais type
    r = client.get("/factorielle/abc")
    assert r.status_code == 422
    assert r.json() == {"resultat": None, "erreur": "Requête invalide", "version": VERSION}
