import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import compter_mots, compter_voyelles, inverser, palindrome

client = TestClient(app)

#Test pour definir si le palindrome est: Normal, limite ou non symetrique
def test_palindrome_normal():
    assert palindrome("kayak") is True


def test_palindrome_limite():
    # Cas limite : un seul caractere
    assert palindrome("a") is True


def test_palindrome_erreur():
    # Chaine non symetrique
    assert palindrome("bonjour") is False


@pytest.mark.parametrize("chaine", ["", "12345", "ka yak"])
def test_palindrome_invalide_leve_erreur(chaine):
    with pytest.raises(ValueError):
        palindrome(chaine)

#Test Clients: Valide, non palindrome, invalide. 

def test_route_palindrome_valide():
    reponse = client.get("/palindrome/radar")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["est_palindrome"] is True


def test_route_palindrome_non_palindrome():
    reponse = client.get("/palindrome/python")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["est_palindrome"] is False


def test_route_palindrome_invalide():
    # Saisie non alphabétique -> erreur HTTP 400
    reponse = client.get("/palindrome/12345")
    assert reponse.status_code == 400
    assert reponse.json()["erreur"] == (
        "Le paramètre 'chaine' est invalide : seules les lettres sont autorisées."
    )


#Test pour compter les voyelles: Normal, majuscules, accents, sans voyelle
def test_compter_voyelles_normal():
    assert compter_voyelles("bonjour") == 3


def test_compter_voyelles_majuscules():
    assert compter_voyelles("AEIOU") == 5


def test_compter_voyelles_accents():
    assert compter_voyelles("été") == 2


def test_compter_voyelles_limite():
    # Cas limite : aucune voyelle
    assert compter_voyelles("bcdfg") == 0


@pytest.mark.parametrize("chaine", ["", "12345", "!?"])
def test_compter_voyelles_sans_lettre_leve_erreur(chaine):
    with pytest.raises(ValueError):
        compter_voyelles(chaine)

#Test Clients: Valide, sans voyelle, invalide.

def test_route_voyelles_valide():
    reponse = client.get("/voyelles/bonjour")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["nombre_voyelles"] == 3


def test_route_voyelles_sans_voyelle():
    reponse = client.get("/voyelles/bcdfg")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["nombre_voyelles"] == 0


def test_route_voyelles_invalide():
    # Saisie sans lettre -> erreur HTTP 400
    reponse = client.get("/voyelles/12345")
    assert reponse.status_code == 400


#Test pour inverser le texte: Normal, majuscules et accents, limite
def test_inverser_normal():
    assert inverser("bonjour") == "ruojnob"


def test_inverser_majuscules_accents():
    assert inverser("Élan") == "nalÉ"


def test_inverser_limite():
    # Cas limite : un seul caractere
    assert inverser("a") == "a"


@pytest.mark.parametrize("chaine", ["", "12345", "abc1"])
def test_inverser_invalide_leve_erreur(chaine):
    with pytest.raises(ValueError):
        inverser(chaine)

#Test Clients: Valide, avec espaces, chiffres seuls, texte avec chiffres.

def test_route_inverser_valide():
    reponse = client.get("/inverser/bonjour")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["inverse"] == "ruojnob"


def test_route_inverser_espaces():
    reponse = client.get("/inverser/bonjour le monde")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["inverse"] == "ednom el ruojnob"


def test_route_inverser_invalide():
    # Saisie de chiffres -> erreur HTTP 400
    reponse = client.get("/inverser/12345")
    assert reponse.status_code == 400


def test_route_inverser_texte_avec_chiffres():
    # Texte melange avec des chiffres -> erreur HTTP 400
    reponse = client.get("/inverser/abc1")
    assert reponse.status_code == 400


#Test pour compter les mots: Normal, limite (espaces en trop), erreur
def test_compter_mots_normal():
    assert compter_mots("bonjour le monde") == 3


def test_compter_mots_limite():
    # Cas limite : un seul mot entoure d'espaces
    assert compter_mots("  bonjour  ") == 1


@pytest.mark.parametrize("texte", ["", "   ", "123 456"])
def test_compter_mots_sans_lettre_leve_erreur(texte):
    with pytest.raises(ValueError):
        compter_mots(texte)

#Test Clients: Valide, un seul mot, invalide.

def test_route_compter_mots_valide():
    reponse = client.get("/compter-mots/bonjour le monde")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"] == {"texte": "bonjour le monde", "nombre_mots": 3}


def test_route_compter_mots_un_mot():
    reponse = client.get("/compter-mots/bonjour")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["nombre_mots"] == 1


def test_route_compter_mots_invalide():
    # Aucune lettre -> erreur HTTP 400
    reponse = client.get("/compter-mots/12345")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] == "Le texte doit contenir au moins une lettre"
