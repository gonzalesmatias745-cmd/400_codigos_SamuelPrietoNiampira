class Libro:
    def __init__(self, titulo):
        self.titulo = titulo

    def leer(self):
        print("Leyendo:", self.titulo)

l = Libro("Python por SamuelPrietoNiampira")
l.leer()
