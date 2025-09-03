class Seguranca:
    
    def _criptografar_mensagem(self) -> str:
        return "protegida"
    
    def mandar_mensagem(self):
        mensagem_criptografada = self._criptografar_mensagem()
        return f"Sua mensagem {mensagem_criptografada}"
    
seguranca = Seguranca()

print(seguranca.mandar_mensagem())