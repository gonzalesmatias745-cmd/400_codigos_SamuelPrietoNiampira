class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def info(self):
        print("Producto:", self.nombre, "| Precio:", self.precio)

p = Producto("SamuelPrietoNiampira", 200)
p.info()
