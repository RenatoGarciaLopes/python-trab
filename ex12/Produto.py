class Produto:
    def __init__(self, nome:str, preco:float):
        self.__nome = nome
        self.__preco = preco
        
    def __str__(self):
        return f"O produto {self.__nome} custa {self.__preco}"
    
    def __eq__(self, other):
        if isinstance(other, Produto):
            return other.__preco == self.__preco
        return False
    
produto1 = Produto("PS5", 4500)
produto2 = Produto("Nintedo Switch", 3200)

print(produto1.__str__())
print(produto1.__eq__(produto2))