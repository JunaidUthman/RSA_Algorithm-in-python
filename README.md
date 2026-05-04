# Implémentation Minimale de RSA

Ce projet est une implémentation éducative et minimaliste de l'algorithme de chiffrement asymétrique RSA (Rivest-Shamir-Adleman) développée de zéro (from scratch) en Python. 

L'objectif principal est de comprendre le fonctionnement mathématique interne de RSA sans s'appuyer sur des bibliothèques cryptographiques externes ni sur les fonctions natives de haut niveau de Python (comme `pow()` avec module). Le projet est découpé en plusieurs modules pour une meilleure lisibilité.

---

## 📁 Structure du Projet

L'application est découpée en 5 fichiers modulaires :

- `math_utils.py` : Contient les outils mathématiques fondamentaux (Euclide étendu, inverse modulaire, exponentiation rapide).
- `prime_utils.py` : Gère la génération et la vérification des nombres premiers.
- `rsa_keys.py` : S'occupe de la génération des clés (publiques et privées) à partir des nombres premiers choisis.
- `rsa_crypto.py` : Implémente la logique d'application RSA (chiffrement et déchiffrement).
- `main.py` : Le point d'entrée exécutable qui orchestre l'ensemble du processus pour l'utilisateur.

---

## 🛠️ Explication Détaillée des Méthodes par Module

### 1. `math_utils.py` (Mathématiques fondamentales)

Ce module est le cœur mathématique du projet RSA.

*   `euclide_etendu(a, b)` :
    *   **Objectif** : Applique l'algorithme d'Euclide étendu.
    *   **Description détaillée** : L'algorithme d'Euclide classique permet de trouver le PGCD (Plus Grand Commun Diviseur) de deux nombres. La version "étendue" va plus loin : elle trouve également les "coefficients de Bézout" $x$ et $y$ tels que $a \cdot x + b \cdot y = \text{PGCD}(a, b)$.
    *   **Utilité dans RSA** : C'est une étape intermédiaire indispensable pour trouver l'inverse modulaire plus tard.

*   `inverse_modulaire(a, n)` :
    *   **Objectif** : Trouver une valeur $d$ telle que $(a \cdot d) \equiv 1 \pmod{n}$.
    *   **Description détaillée** : Utilise la fonction `euclide_etendu` vue précédemment. Si le $\text{PGCD}(a, n) = 1$ (c'est-à-dire que $a$ et $n$ sont premiers entre eux), alors le coefficient $x$ renvoyé par Euclide étendu correspond à l'inverse modulaire de $a$ modulo $n$.
    *   **Utilité dans RSA** : Sert à calculer **la clé privée $d$** (l'inverse de l'exposant public $e$ modulo $\phi(n)$).

*   `exponentiation_rapide(base, exposant, modulo)` :
    *   **Objectif** : Calculer efficacement $\text{base}^{\text{exposant}} \pmod{\text{modulo}}$.
    *   **Description détaillée** : Dans RSA, les exposants sont souvent très grands. Si on devait multiplier la `base` par elle-même `exposant` fois, le programme serait bien trop lent. Cette méthode (dite *Square-and-Multiply*) réduit la complexité de $O(E)$ à $O(\log E)$ en décomposant l'exposant en binaire effectuant des mises au carré successives.
    *   **Utilité dans RSA** : Est utilisée aussi bien pour l'étape du **chiffrement** ($c = m^e \pmod{n}$) que du **déchiffrement** ($m = c^d \pmod{n}$).

---

### 2. `prime_utils.py` (Gestion des nombres premiers)

Les algorithmes asymétriques se basent sur des nombres premiers.

*   `est_premier(n)` :
    *   **Objectif** : Vérifier si le nombre $n$ est un nombre premier (divisible uniquement par 1 et par lui-même).
    *   **Description détaillée** : Implémente un test de primalité par division d'essais en ignorant les pairs, en itérant seulement par pas de 6 de la racine carrée vers le bas. C'est suffisant et valide pour de petits nombres générés sans bibliothèques spécialisées.

*   `generer_nombre_premier_aleatoire(min_val, max_val)` :
    *   **Objectif** : Trouver un nombre premier compris entre un intervalle donné.
    *   **Description détaillée** : Fonctionne via un algorithme de force brute aléatoire. Il pioche un nombre au hasard entre `min_val` et `max_val` et utilise `est_premier()` pour le tester jusqu'à ce qu'un nombre valide soit trouvé.

---

### 3. `rsa_keys.py` (Génération des Clés)

S'occupe de mettre en place le trousseau RSA. 

*   `generer_cles(p, q)` :
    *   **Objectif** : Calculer le module $n$, l'indicatrice $\phi(n)$, et les composantes des clés $e$ et $d$.
    *   **Description détaillée** : 
        1. **Module $n$** : Calculé par $n = p \times q$. Il fera partie à la fois de la clé publique et de la clé privée.
        2. **Indicatrice d'Euler $\phi(n)$** : La quantité de nombres premiers avec $n$. Pour le produit de deux nombres premiers, cela équivaut logiquement à $(p-1) \times (q-1)$.
        3. **Exposant Public $e$** : Un nombre qui doit être premier avec $\phi(n)$. Dans cette implémentation robuste, on le détermine en scannant à partir de $3$ jusqu'à trouver un PGCD de $1$ avec $\phi(n)$.
        4. **Exposant Privé $d$** : Déduit par la fonction d'`inverse_modulaire` sur $e$ et $\phi(n)$.
    *   **Retour** : Les composants nécessaires pour chiffrer $(e, n)$ et pour déchiffrer $(d, n)$.

---

### 4. `rsa_crypto.py` (Algorithme de cryptage/décryptage)

Consomme les clés générées pour altérer les messages.

*   `chiffrer(message, e, n)` :
    *   **Objectif** : Traduire un message en texte clair vers une série mathématique illisible.
    *   **Description détaillée** : Convertit chaque caractère du `message` en sa valeur numérique ASCII exacte via la fonction native interne de python `ord()`. Ensuite, chaque composante numérique subit l'exponentiation rapide sous le format public : $C = m^e \pmod{n}$.

*   `dechiffrer(message_chiffre, d, n)` :
    *   **Objectif** : Faire l'action inverse de l'algorithme "chiffrer".
    *   **Description détaillée** : Prend chaque entier de la liste reçue et applique la clé privée : $M = c^d \pmod{n}$. L'entier en clair résultant est ensuite converti en son format de caractère via la fonction `chr()`.

---

### 5. `main.py` (Le cœur applicatif)

C'est l'orchestrateur du projet. 
Le script central va unifier l'ensemble du workflow de manière logique :
1. Il importe toutes les méthodes nécessaires pour construire un parcours RSA fonctionnel.
2. Il génère purement aléatoirement $p$ et $q$.
3. Il fait office d'autorité de certification locale non-officielle via le calcul des clés publiques/privées qu'il va retenir en console.
4. Il offre une invite console interactive via un `input()`.
5. Il démontre la validité de tous ses concepts en chiffrant le texte inséré par l'utilisateur...
6. ...Puis en le déchiffrant lui-même pour prouver le bon fonctionnement de l'algorithme complet.

---

## 🚀 Exécution

Pour lancer le TP et l'expérimenter localement, exécutez la méthode principale dans votre terminal :

```bash
python main.py
```
