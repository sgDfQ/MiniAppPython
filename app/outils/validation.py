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


def telephone(numero):
    """Indique si le numéro est un numéro de téléphone français valide :
    10 chiffres commençant par 0 (hors 00), ou +33 suivi de 9 chiffres.
    Les espaces, points et tirets entre les chiffres sont acceptés.
    Lève ValueError s'il est vide."""
    _verifier_non_vide(numero, "numero")
    chiffres = re.sub(r"[ .-]", "", numero)
    return re.fullmatch(r"(0|\+33)[1-9][0-9]{8}", chiffres) is not None
