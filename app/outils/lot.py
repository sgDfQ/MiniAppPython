from app.outils.conversion import celsius_fahrenheit
from app.outils.math import factorielle
from app.outils.texte import compter_mots
from app.outils.validation import email_valide

# Nom de l'opération -> (fonction, types de valeur acceptés)
OPERATIONS = {
    "factorielle": (factorielle, (int,)),
    "compter_mots": (compter_mots, (str,)),
    "celsius_fahrenheit": (celsius_fahrenheit, (int, float)),
    "email_valide": (email_valide, (str,)),
}


def traiter_lot(operation, valeurs):
    """Applique une opération à chaque valeur et renvoie un résultat par valeur.

    Une valeur invalide a son propre message d'erreur, sans bloquer les autres.
    Lève ValueError si l'opération est inconnue.
    """
    if operation not in OPERATIONS:
        raise ValueError(f"Opération inconnue. Opérations disponibles : {', '.join(OPERATIONS)}")

    fonction, types = OPERATIONS[operation]
    resultats = []
    for valeur in valeurs:
        resultat, erreur = None, None
        try:
            if type(valeur) not in types:
                raise ValueError("Type de valeur invalide pour cette opération")
            resultat = fonction(valeur)
        except (ValueError, OverflowError) as e:
            erreur = str(e)
        resultats.append({"valeur": valeur, "resultat": resultat, "erreur": erreur})
    return resultats
