from abc import ABC, abstractmethod
import math

class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"

class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2

class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur

class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur

# EXTENSION 1 : Carré dérivé de Rectangle
class Carre(Rectangle):
    def __init__(self, cote):
        super().__init__(cote, cote)

# EXTENSION 2 : Mixin pour couleur
class ColorMixin:
    def __init__(self, couleur="noir"):
        self.couleur = couleur

    def __str__(self):
        return f"{self.__class__.__name__} ({self.couleur}) – aire : {self.aire():.2f}"

# Exemple d’utilisation d’un Mixin
class CercleColoré(ColorMixin, Cercle):
    def __init__(self, rayon, couleur="rouge"):
        ColorMixin.__init__(self, couleur)
        Cercle.__init__(self, rayon)

if __name__ == "__main__":
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(4),
        CercleColoré(2, "bleu")
    ]

    for f in formes:
        print(f)