class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar(self, nota):
        self.notas.append(nota)

    def promedio(self):
        print("Promedio:", sum(self.notas)/len(self.notas))

e = Estudiante("SamuelPrietoNiampira")
e.agregar(4)
e.agregar(5)
e.promedio()
