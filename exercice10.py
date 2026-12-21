
from validateurs import valider_positif


class Rectangle:

    def __init__(self, largeur: float, hauteur: float):
        if largeur <= 0 or hauteur <= 0:
            raise ValueError("La largeur et la hauteur doivent être positives.")

        self.largeur = largeur
        self.hauteur = hauteur

    @valider_positif(1)
    def aire(self, facteur: float = 1.0) -> float:
        return self.largeur * self.hauteur * facteur


# Test
rect = Rectangle(5, 10)

print("Aire normale :", rect.aire())

try:
    print("Aire avec facteur négatif :", rect.aire(-1))
except ValueError as e:
    print("Erreur :", e)
