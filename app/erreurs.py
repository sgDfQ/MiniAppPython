from fastapi import HTTPException

VERSION = "1.3.0"


def erreur_400(message: str) -> HTTPException:
    """Construit l'erreur HTTP 400 utilisée par toutes les routes."""
    return HTTPException(status_code=400, detail=message)


def reponse(resultat=None, erreur=None) -> dict:
    """Format commun à toutes les réponses de l'API."""
    return {"resultat": resultat, "erreur": erreur, "version": VERSION}
