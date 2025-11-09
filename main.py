"""Programme affichant tous les nombres premiers inférieurs à 100."""

from math import sqrt

#### Fonction secondaire

def isprime(p):
    """Renvoie True si p est un nombre premier, sinon False."""
    # votre code ici
    #p = int(input("Entrez un nombre entier : "))
    if p < 2:
        return False

    d = 2
    while d <= sqrt(p):
        if p % d == 0:
            return False
        d += 1
    return True


#### Fonction principale

def main():
    """Affiche les nombres premiers de 0 à 99."""
    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()


if __name__ == "__main__":
    main()
