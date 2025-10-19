class Animal:
    especie = "Mamífero"

    def __init__(self, nombre):
        self.nombre = nombre

a = Animal("SamuelPrietoNiampira")
print(a.nombre, "-", a.especie)
