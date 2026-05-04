from math_utils import exponentiation_rapide

def chiffrer(message, e, n):
    """
    Chiffre une chaîne de caractères en utilisant la clé publique (e, n).
    """
    message_chiffre = []
    for caractere in message:
        m = ord(caractere)
        c = exponentiation_rapide(m, e, n)
        message_chiffre.append(c)
    return message_chiffre

def dechiffrer(message_chiffre, d, n):
    """
    Déchiffre une liste d'entiers en utilisant la clé privée (d, n).
    """
    message_clair = ""
    for c in message_chiffre:
        m = exponentiation_rapide(c, d, n)
        message_clair += chr(m)
    return message_clair
