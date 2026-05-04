from prime_utils import generer_nombre_premier_aleatoire
from rsa_keys import generer_cles
from rsa_crypto import chiffrer, dechiffrer

if __name__ == "__main__":
    print("=" * 60)
    print("          TP : IMPLÉMENTATION MINIMALE DE RSA")
    print("=" * 60)
    
    print("\n[!] Génération automatique de deux nombres premiers p et q...")
    p = generer_nombre_premier_aleatoire(100, 500)
    q = generer_nombre_premier_aleatoire(100, 500)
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
    message = input("Veuillez saisir un mot ou un court message à chiffrer : ")
    print("-" * 60)
    
    print(f"\n[ÉTAPE 1] Chiffrement avec la clé publique (e={e}, n={n})...")
    texte_chiffre = chiffrer(message, e, n)
    print(f" -> Texte chiffré (entiers) : {texte_chiffre}")
    
    print(f"\n[ÉTAPE 2] Déchiffrement avec la clé privée (d={d}, n={n})...")
    texte_dechiffre = dechiffrer(texte_chiffre, d, n)
    print(f" -> Message original récupéré : {texte_dechiffre}")
    
    print("\n" + "=" * 60)
    print("                      FIN DU TP")
    print("=" * 60)
