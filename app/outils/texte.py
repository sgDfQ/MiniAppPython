VOYELLES = "aeiouyàâäéèêëîïôöùûüÿ"


def palindrome(chaine):
    """Indique si la chaîne est un palindrome, sans tenir compte de la casse.

    Lève ValueError si la chaîne est vide ou contient autre chose que des lettres.
    """
    if not chaine or not chaine.isalpha():
        raise ValueError(
            "Le paramètre 'chaine' est invalide : seules les lettres sont autorisées."
        )

    chaine = chaine.lower()
    i, longueur = 0, len(chaine)

    while i < longueur:
        if chaine[i] != chaine[-i - 1]:
            return False
        i += 1

    return True


def compter_voyelles(chaine):
    """Compte les voyelles, accentuées comprises.

    Lève ValueError si la chaîne ne contient aucune lettre.
    """
    if not any(caractere.isalpha() for caractere in chaine):
        raise ValueError("La chaîne doit contenir au moins une lettre")

    total = 0
    for caractere in chaine.lower():
        if caractere in VOYELLES:
            total += 1
    return total


def inverser(chaine):
    """Renvoie la chaîne inversée.

    Lève ValueError si la chaîne ne contient aucune lettre ou contient un chiffre.
    """
    a_lettre = any(caractere.isalpha() for caractere in chaine)
    a_chiffre = any(caractere.isdigit() for caractere in chaine)
    if not a_lettre or a_chiffre:
        raise ValueError("La chaîne doit contenir du texte, sans chiffres")

    return chaine[::-1]


def compter_mots(texte):
    """Compte les mots du texte (séparés par des espaces).

    Lève ValueError si le texte ne contient aucune lettre.
    """
    if not any(caractere.isalpha() for caractere in texte):
        raise ValueError("Le texte doit contenir au moins une lettre")

    return len(texte.split())


if __name__ == "__main__":
    if palindrome(input()):
        print("Palindrome.")
    else:
        print("Pas palindrome.")
