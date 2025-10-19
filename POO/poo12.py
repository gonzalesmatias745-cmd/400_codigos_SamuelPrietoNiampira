class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def cumplir(self):
        self.edad += 1
        print(self.nombre, "ahora tiene", self.edad)

p = Persona("SamuelPrietoNiampira", 18)
p.cumplir()
