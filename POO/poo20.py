class Figura:
    def area(self):
        pass

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        print("Área:", self.lado ** 2)

f = Cuadrado(4)
f.area()
