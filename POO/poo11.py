class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        print("Área:", self.base * self.altura)

r = Rectangulo(4, 5)
r.area()
