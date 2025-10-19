class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, cantidad):
        self.saldo += cantidad
        print("Saldo actual:", self.saldo)

c = Cuenta(100)
c.depositar(50)
