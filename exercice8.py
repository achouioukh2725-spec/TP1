
class Vecteur2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, autre: 'Vecteur2D') -> 'Vecteur2D':
        """Addition de deux vecteurs."""
        return Vecteur2D(
            self.x + autre.x,
            self.y + autre.y
        )

    def __sub__(self, autre: 'Vecteur2D') -> 'Vecteur2D':
        """Soustraction de deux vecteurs."""
        return Vecteur2D(
            self.x - autre.x,
            self.y - autre.y
        )

    def __mul__(self, scalaire: float) -> 'Vecteur2D':
        """Multiplication par un scalaire."""
        return Vecteur2D(
            self.x * scalaire,
            self.y * scalaire
        )

    def __eq__(self, autre: object) -> bool:
        """Comparaison de deux vecteurs."""
        if not isinstance(autre, Vecteur2D):
            return False

        return self.x == autre.x and self.y == autre.y

    def __repr__(self):
        return f"Vecteur2D({self.x}, {self.y})"


# Création de deux vecteurs
v1 = Vecteur2D(1, 2)
v2 = Vecteur2D(3, 4)

# Addition
v3 = v1 + v2
print("Addition :", v3)

# Soustraction
v4 = v2 - v1
print("Soustraction :", v4)

# Multiplication
v5 = v1 * 2
print("Multiplication :", v5)

# Comparaison
print("Égalité :", v1 == Vecteur2D(1, 2))
