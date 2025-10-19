class Persona:
    def __init__(self, nombre):
        self.__nombre = nombre

    def ver(self):
        print("Nombre privado:", self.__nombre)

p = Persona("SamuelPrietoNiampira")
p.ver()
