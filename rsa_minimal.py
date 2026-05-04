import random

# =====================================================================
# Fonctions Mathématiques de Base (Implémentation Manuelle)
# =====================================================================

def euclide_etendu(a, b):
    """
    Algorithme d'Euclide étendu.
    Retourne le PGCD de a et b ainsi que les coefficients de Bézout x et y.
    Tel que : a*x + b*y = pgcd(a, b)
    """
    # Initialisation des variables
    r_prev, r = a, b
    x_prev, x = 1, 0
    y_prev, y = 0, 1
    
    while r != 0:
        quotient = r_prev // r
        # Mise à jour des restes
        r_prev, r = r, r_prev - quotient * r
        # Mise à jour des coefficients de Bézout x
        x_prev, x = x, x_prev - quotient * x
        # Mise à jour des coefficients de Bézout y
        y_prev, y = y, y_prev - quotient * y
        
    return r_prev, x_prev, y_prev

def inverse_modulaire(a, n):
    """
    Calcule l'inverse modulaire de 'a' modulo 'n' en utilisant l'algorithme d'Euclide étendu.
    Retourne d tel que (a * d) % n == 1.
    """
    pgcd, x, y = euclide_etendu(a, n)
    if pgcd != 1:
        raise ValueError("L'inverse modulaire n'existe pas car a et n ne sont pas premiers entre eux.")
    # On s'assure que le résultat soit positif modulo n
    return x % n

def exponentiation_rapide(base, exposant, modulo):
    """
    Calcule (base^exposant) % modulo en utilisant l'algorithme d'exponentiation modulaire rapide.
    (O(log exposant) au lieu de O(exposant))
    """
    resultat = 1
    base = base % modulo
    
    while exposant > 0:
        # Si le bit de poids faible de l'exposant est 1 (exposant impair)
        if (exposant % 2) == 1:
            resultat = (resultat * base) % modulo
        
        # Décalage des bits de l'exposant (division entière par 2)
        exposant = exposant // 2
        
        # Mise au carré de la base pour le bit suivant
        base = (base * base) % modulo
        
    return resultat

# =====================================================================
# Fonctions Supplémentaires (Génération de Clé)
# =====================================================================

def est_premier(n):
    """
    Test de primalité basique. 
     Puisque l'utilisation de bibliothèques externes est interdite,
     on se contente d'une division par essais pour des nombres de taille raisonnable.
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
    """Génère un nombre premier aléatoire basique."""
    while True:
        candidat = random.randint(min_val, max_val)
        if est_premier(candidat):
            return candidat

def generer_cles(p, q):
    """
    Calcule n, phi(n), e et d à partir de deux nombres premiers distincts p et q.
    """
    # 1. Calcul du module n
    n = p * q
    
    # 2. Calcul de l'indicatrice d'Euler phi_n (le totient)
    phi_n = (p - 1) * (q - 1)
    
    # 3. Choix de e (clé publique)
    # e doit être premier avec phi_n (PGCD(e, phi_n) == 1). 
    # Souvent, 3 ou 65537 est utilisé. Ici, on va chercher le plus petit e possible (> 2).
    e = 3
    while True:
        pgcd, _, _ = euclide_etendu(e, phi_n)
        if pgcd == 1:
            break
        e += 1
        
    # 4. Calcul de d (clé privée)
    # d est l'inverse modulaire de e modulo phi_n
    d = inverse_modulaire(e, phi_n)
    
    return n, phi_n, e, d

# =====================================================================
# Fonctions de Chiffrement et Déchiffrement
# =====================================================================

def chiffrer(message, e, n):
    """
    Chiffre une chaîne de caractères en utilisant la clé publique (e, n).
    Chaque caractère est transformé en sa valeur ASCII puis chiffré.
    """
    message_chiffre = []
    for caractere in message:
        # Conversion du caractère en entier (ordre ASCII)
        m = ord(caractere)
        # Application de la formule : c = m^e % n
        c = exponentiation_rapide(m, e, n)
        message_chiffre.append(c)
    return message_chiffre

def dechiffrer(message_chiffre, d, n):
    """
    Déchiffre une liste d'entiers en utilisant la clé privée (d, n).
    Chaque entier déchiffré est ensuite reconverti en caractère.
    """
    message_clair = ""
    for c in message_chiffre:
        # Application de la formule : m = c^d % n
        m = exponentiation_rapide(c, d, n)
        # Conversion de l'entier en caractère ASCII
        message_clair += chr(m)
    return message_clair

# =====================================================================
# Bloc Principal Exécutable
# =====================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("          TP : IMPLÉMENTATION MINIMALE DE RSA")
    print("=" * 60)
    
    # Demande d'interaction utilisateur réduite au strict nécessaire
    print("\n[!] Génération automatique de deux nombres premiers p et q...")
    p = generer_nombre_premier_aleatoire(100, 500)
    q = generer_nombre_premier_aleatoire(100, 500)
    # S'assurer que p et q sont différents
    while p == q:
        q = generer_nombre_premier_aleatoire(100, 500)
        
    print(f" -> Nombre premier p généré : {p}")
    print(f" -> Nombre premier q généré : {q}")
    
    print("\n[!] Génération des clés RSA...")
    n, phi_n, e, d = generer_cles(p, q)
    
    print(f" -> Modulo public (n = p * q) : {n}")
    print(f" -> Indicatrice d'Euler (phi(n)) : {phi_n}")
    print(f" -> Exposant public (e) : {e}")
    print(f" -> Exposant privé (d) : {d}")
    
    print("\n" + "-" * 60)
    # L'utilisateur ne saisit que le message
    message = input("Veuillez saisir un mot ou un court message à chiffrer : ")
    print("-" * 60)
    
    # Chiffrement
    print(f"\n[ÉTAPE 1] Chiffrement avec la clé publique (e={e}, n={n})...")
    texte_chiffre = chiffrer(message, e, n)
    print(f" -> Texte chiffré (entiers) : {texte_chiffre}")
    
    # Déchiffrement
    print(f"\n[ÉTAPE 2] Déchiffrement avec la clé privée (d={d}, n={n})...")
    texte_dechiffre = dechiffrer(texte_chiffre, d, n)
    print(f" -> Message original récupéré : {texte_dechiffre}")
    
    print("\n" + "=" * 60)
    print("                      FIN DU TP")
    print("=" * 60)
