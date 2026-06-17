class CuentaBancaria:

    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto
        print("Depósito realizado")

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            print("Retiro exitoso")
        else:
            print("Saldo insuficiente")

    def mostrar_saldo(self):
        print("Titular:", self.titular)
        print("Saldo actual:", self.saldo)


cuenta1 = CuentaBancaria("José", 100)

cuenta1.depositar(50)
cuenta1.retirar(80)
cuenta1.mostrar_saldo()