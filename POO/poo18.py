class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.leido = False

    def leer(self):
        self.leido = True
        print("Leído:", self.titulo)

l = Libro("Python con SamuelPrietoNiampira")
l.leer()
