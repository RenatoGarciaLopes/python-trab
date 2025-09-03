class Funcionario:
    
    empresa = None

    def __init__(self, empresa: str):
        type(self).empresa = empresa
    
    @classmethod
    def trocar_empresa (cls, trocar_empresa:str):
        cls.empresa = trocar_empresa
    
funcionario1 = Funcionario("Flugo")
funcionario2 = Funcionario("Flugo")

print(funcionario1.empresa)
print(funcionario2.empresa)

Funcionario.trocar_empresa("Google")

print(funcionario1.empresa)
print(funcionario2.empresa)