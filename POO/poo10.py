class Animal:
    def sonido(self):
        print("Sonido genérico")

class Perro(Animal):
    def sonido(self):
        print("Guau de SamuelPrietoNiampira")

p = Perro()
p.sonido()
