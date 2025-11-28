class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")

class Chien(Animal):
    def parler(self):
        return "Ouaf !"

class Chat(Animal):
    def parler(self):
        return "Miaou !"

# EXTENSION : Vache
class Vache(Animal):
    def parler(self):
        return "Meuh !"

# Fonction polymorphe
def faire_parler(animal):
    print(animal.parler())

# EXTENSION : Duck typing → pas besoin d’hériter
class Robot:
    def parler(self):
        return "Bip bop."

if __name__ == "__main__":
    animaux = [Chien(), Chat(), Vache(), Robot(), Chien()]

    for a in animaux:
        faire_parler(a)