
import math

class Cercle:
    def __init__(self, rayon: float):
        self.rayon = rayon

    @property
    def rayon(self):
        """Permet de lire le rayon."""
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        """Vérifie que le rayon est positif."""
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")

        self._rayon = valeur

    def aire(self) -> float:
        return math.pi * self.rayon ** 2

    def perimetre(self) -> float:
        return 2 * math.pi * self.rayon

    def __str__(self):
        return f"Cercle(rayon={self.rayon})"


# Création d'un cercle
c = Cercle(5.0)

# Calculer l'aire
print("Aire :", c.aire())

# Calculer le périmètre
print("Périmètre :", c.perimetre())

# Afficher le cercle
print(c)

# Tester la validation
try:
    c.rayon = -10
except ValueError as e:
    print("Erreur interceptée :", e)
