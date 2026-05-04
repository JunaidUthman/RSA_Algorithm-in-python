from math_utils import euclide_etendu, inverse_modulaire

def generer_cles(p, q):
    """
    Calcule n, phi(n), e et d à partir de deux nombres premiers distincts p et q.
    """
    n = p * q
    phi_n = (p - 1) * (q - 1)
    
    e = 3
    while True:
        pgcd, _, _ = euclide_etendu(e, phi_n)
        if pgcd == 1:
            break
        e += 1
        
    d = inverse_modulaire(e, phi_n)
    
    return n, phi_n, e, d
