class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")

class Chien(Animal):
    def parler(self):
        return "Ouaf !"

class Chat(Animal):
    def parler(self):
        return "Miaou !"

class Vache(Animal):
    def parler(self):
        return "Meuh !"

class Robot:
    def parler(self):
        return "Bip bop !"

def faire_parler(objet):
    print(objet.parler())

objets = [Chien(), Chat(), Vache(), Chien(), Robot()]

for o in objets:
    faire_parler(o)
