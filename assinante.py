import hashlib
import random

class Assinante:  
    def __init__(self, nome: str, plano: str, senha_plano: str):
        self.id_conta = random.randint(1000, 9999)
        self.nome = nome
        self.plano = plano
        self.senha_hash = self._gerar_hash(senha_plano)
    
    def _gerar_hash(self, senha_plano):
        return hashlib.sha256(senha_plano.encode()).hexdigest()
    
    def exibir_dados(self):
        return (
            f"ID: {self.id_conta} | "
            f"Nome: {self.nome} | "
            f"Plano: {self.plano}\n"
        )