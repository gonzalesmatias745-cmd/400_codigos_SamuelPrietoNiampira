class Persona:
    def __init__(self, SamuelPrietoNiampira):
        self.nombre = SamuelPrietoNiampira

    def saludar(self):
        print("Hola, soy", self.nombre)

p = Persona("SamuelPrietoNiampira")
p.saludar()
