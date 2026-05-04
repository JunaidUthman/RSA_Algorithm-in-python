def euclide_etendu(a, b):
    """
    Algorithme d'Euclide étendu.
    Retourne le PGCD de a et b ainsi que les coefficients de Bézout x et y.
    Tel que : a*x + b*y = pgcd(a, b)
    """
    r_prev, r = a, b
    x_prev, x = 1, 0
    y_prev, y = 0, 1
    
    while r != 0:
        quotient = r_prev // r
        r_prev, r = r, r_prev - quotient * r
        x_prev, x = x, x_prev - quotient * x
        y_prev, y = y, y_prev - quotient * y
        
    return r_prev, x_prev, y_prev

def inverse_modulaire(a, n):
    """
    Calcule l'inverse modulaire de 'a' modulo 'n' en utilisant l'algorithme d'Euclide étendu.
    """
    pgcd, x, y = euclide_etendu(a, n)
    if pgcd != 1:
        raise ValueError("L'inverse modulaire n'existe pas car a et n ne sont pas premiers entre eux.")
    return x % n

def exponentiation_rapide(base, exposant, modulo):
    """
    Calcule (base^exposant) % modulo en utilisant l'exponentiation rapide.
    """
    resultat = 1
    base = base % modulo
    
    while exposant > 0:
        if (exposant % 2) == 1:
            resultat = (resultat * base) % modulo
        exposant = exposant // 2
        base = (base * base) % modulo
        
    return resultat
