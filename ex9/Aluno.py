class Aluno :
    
    def __init__(self, nome:str, notas:list [float]) :
        self.__nome = nome
        self.__notas = notas
        
    def get_nome(self):
        return self.__nome
    
    def get_notas(self):
        return self.__notas
    
    def calculaMedia(self) -> float:
        quantidade = len(self.__notas)
        return sum(self.__notas) / quantidade;
    
    def aprovado(self, media) -> str:
        if(media >= 7):
            return f"O aluno {self.__nome} está aprovado!"
        else:
            return f"O aluno {self.__nome} está reprovado!"
        
        
aluno = Aluno("eclipse", [10, 5, 3, 8, 7.5])

media = aluno.calculaMedia()
print(f"Media do aluno {aluno.get_nome()} eh {media}")
print(aluno.aprovado(media))
    