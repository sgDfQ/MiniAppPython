import pytest
from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.main import app
from app.outils.validation import code_postal, email_valide, mdp_robuste


def test_email_valide_normal():
    assert email_valide("noe@mail.fr") is True


def test_email_valide_limite():
    assert email_valide("a@b.co") is True


def test_email_valide_erreur():
    assert email_valide("pas-un-email") is False


def test_email_vide_leve_erreur():
    with pytest.raises(ValueError):
        email_valide("")


client = TestClient(app)


def test_route_email_valide():
    reponse = client.get("/email-valide/noe@mail.fr")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["valide"] is True


def test_route_email_invalide():
    # Une valeur invalide est une réponse normale : 200 avec valide à false
    reponse = client.get("/email-valide/pas-un-email")
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": {"email": "pas-un-email", "valide": False}, "erreur": None, "version": VERSION}


def test_route_email_vide():
    # Paramètre vide (espaces) -> requête mal formée
    reponse = client.get("/email-valide/%20")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"]


def test_mdp_robuste_normal():
    assert mdp_robuste("Abcdefg1") is True


def test_mdp_robuste_limite():
    assert mdp_robuste("Abcdef1") is False


def test_mdp_robuste_erreur():
    assert mdp_robuste("abcdefgh") is False


def test_mdp_robuste_vide_leve_erreur():
    with pytest.raises(ValueError):
        mdp_robuste("")


def test_route_mdp_robuste():
    reponse = client.post("/mdp-robuste", json={"mdp": "Abcdefg1"})
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": {"valide": True}, "erreur": None, "version": VERSION}


def test_route_mdp_faible():
    reponse = client.post("/mdp-robuste", json={"mdp": "abc"})
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": {"valide": False}, "erreur": None, "version": VERSION}


def test_route_mdp_vide():
    reponse = client.post("/mdp-robuste", json={"mdp": ""})
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"]


def test_route_mdp_ne_passe_plus_par_l_url():
    # L'ancienne route GET avec le mot de passe dans l'URL n'existe plus
    reponse = client.get("/mdp-robuste/Abcdefg1")
    assert reponse.status_code == 404


def test_code_postal_normal():
    assert code_postal("75001") is True


def test_code_postal_limite():
    assert code_postal("00000") is True
    assert code_postal("7500") is False
    assert code_postal("750011") is False


def test_code_postal_erreur():
    assert code_postal("75A01") is False


def test_code_postal_vide_leve_erreur():
    with pytest.raises(ValueError):
        code_postal("")


def test_route_code_postal():
    reponse = client.get("/code-postal/75001")
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": {"code": "75001", "valide": True}, "erreur": None, "version": VERSION}


def test_route_code_postal_invalide():
    reponse = client.get("/code-postal/abcde")
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": {"code": "abcde", "valide": False}, "erreur": None, "version": VERSION}


def test_route_code_postal_vide():
    reponse = client.get("/code-postal/%20")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"]
