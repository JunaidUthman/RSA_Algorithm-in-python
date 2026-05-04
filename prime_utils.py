import random

def est_premier(n):
    """
    Test de primalité basique.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def generer_nombre_premier_aleatoire(min_val=100, max_val=1000):
    """Génère un nombre premier aléatoire."""
    while True:
        candidat = random.randint(min_val, max_val)
        if est_premier(candidat):
            return candidat
