class Mascota:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def mostrar(self):
        print(f"{self.nombre} es un {self.especie}")

m = Mascota("SamuelPrietoNiampira", "perro")
m.mostrar()
