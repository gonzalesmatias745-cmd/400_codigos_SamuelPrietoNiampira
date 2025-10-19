class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def mostrar(self):
        print(f"{self.nombre} gana ${self.salario}")

e = Empleado("SamuelPrietoNiampira", 2000)
e.mostrar()
