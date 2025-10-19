class Estudiante:
    def __init__(self, SamuelPrietoNiampira, edad):
        self.nombre = SamuelPrietoNiampira
        self.edad = edad

    def mostrar(self):
        print(f"{self.nombre} tiene {self.edad} años")

e = Estudiante("SamuelPrietoNiampira", 20)
e.mostrar()
