class Animal:
    def __init__(self, SamuelPrietoNiampira):
        self.nombre = SamuelPrietoNiampira

    def hablar(self):
        print(self.nombre, "hace un sonido")

perro = Animal("SamuelPrietoNiampira")
perro.hablar()
