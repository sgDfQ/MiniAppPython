import re


def _verifier_non_vide(valeur, nom):
    """Refuse une valeur vide : la requête est alors mal formée, pas invalide."""
    if not valeur or not valeur.strip():
        raise ValueError(f"Le paramètre '{nom}' ne doit pas être vide")


def email_valide(email):
    """Indique si l'email a un format valide. Lève ValueError s'il est vide."""
    _verifier_non_vide(email, "email")
    motif = r"[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}"
    resultat = re.fullmatch(motif, email)
    return resultat is not None


def mdp_robuste(mdp):
    """Indique si le mot de passe a 8 caractères minimum, avec majuscule,
    minuscule et chiffre. Lève ValueError s'il est vide."""
    _verifier_non_vide(mdp, "mdp")
    a_majuscule = False
    a_minuscule = False
    a_chiffre = False

    for caractere in mdp:
        if caractere.isupper():
            a_majuscule = True
        if caractere.islower():
            a_minuscule = True
        if caractere.isdigit():
            a_chiffre = True

    return len(mdp) >= 8 and a_majuscule and a_minuscule and a_chiffre


def code_postal(code):
    """Indique si le code est un code postal français à 5 chiffres.
    Lève ValueError s'il est vide."""
    _verifier_non_vide(code, "code")
    return re.fullmatch(r"[0-9]{5}", code) is not None
