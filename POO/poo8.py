class Vehiculo:
    def __init__(self, marca):
        self.marca = marca
        self.velocidad = 0

    def acelerar(self):
        self.velocidad += 10
        print(self.marca, "va a", self.velocidad, "km/h")

v = Vehiculo("SamuelPrietoNiampira")
v.acelerar()
