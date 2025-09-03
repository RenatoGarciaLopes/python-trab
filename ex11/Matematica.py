class Matematica:

    def __init__(self, a):
        self.a = a
    
    def IsPrimo (self):
        numero = self.a
        if numero is None:
            return False
        if numero < 2:
            return False
        if numero == 2:
            return True
        if numero % 2 == 0:
            return False
        limite = int(numero ** 0.5) + 1
        for divisor in range(3, limite, 2):
            if numero % divisor == 0:
                return False
        return True


matematica = Matematica(11)
matematica1 = Matematica(8)

print(matematica.IsPrimo())
print(matematica1.IsPrimo())