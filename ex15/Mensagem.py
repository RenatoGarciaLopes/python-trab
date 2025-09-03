class Mensagem:
    
    def enviar(self, texto, destinatario:str):
        if isinstance(texto, str):
            return f"Mensagem: {texto} Para: {destinatario}"
        elif isinstance(texto, int):
            return f"Mensagem: {texto} Para: {destinatario}"
        else:
            return "Texto invalido. Apenas strings ou inteiros"
        
mensagem = Mensagem()

print(mensagem.enviar("Gosto de pacoca", "Rodrigo"))
print(mensagem.enviar(123, "Matheus"))
print(mensagem.enviar(9.8, "Denilson"))
            