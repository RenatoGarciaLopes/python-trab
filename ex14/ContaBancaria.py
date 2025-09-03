class ContaBancaria:

    def __init__(self, saldo):
        self.saldo = saldo

    @property
    def Saldo(self):
        return self.saldo

    @Saldo.setter
    def Saldo(self, saldo):
        self.saldo = saldo


conta = ContaBancaria(1000)
print(conta.Saldo)

conta.Saldo = conta.Saldo + 1000

print(conta.Saldo)