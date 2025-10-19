class Coche:
    def __init__(self, marca):
        self.marca = marca

    def mostrar(self):
        print("Coche marca:", self.marca)

auto = Coche("SamuelPrietoNiampira")
auto.mostrar()
