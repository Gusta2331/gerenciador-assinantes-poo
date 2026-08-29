from assinante import Assinante
import assinante

class PlataformaStreaming():
    PLANOS = {
        1: "Básico",
        2: "Padrão",
        3: "Premium"
    }
    
    def __init__(self):
        self.assinantes = []
        
    def adicionar_plano(self, nome_plano):
        nome_plano = nome_plano.strip()
        
        if not nome_plano:
            return False
        
        if nome_plano in self.PLANOS.values():
            return False
        
        novo_id_plano = max(self.PLANOS.keys()) + 1
        self.PLANOS[novo_id_plano] = nome_plano
        return novo_id_plano
        
    def cadastrar_assinante(self, assinante):
        self.assinantes.append(self.assinante)
        
    def listar_assisnantes(self):
        if not self.assinantes:
            print("-" * 50)
            print("Nenhum assinante cadastrado!")
            return
        
        for assinante in self.assinantes:
            print(assinante.exibir_dados())
    
    def buscar_id(self, id_conta):
        for assinante in self.assinantes:
            if assinante.id_conta == id_conta:
                return assinante
        
        return None
        
    def cancelar_assinantura(self, id_conta):
        assinante = self.buscar_id(id_conta)
        
        if assinante is None:
            print("-" * 50)
            print("Assinante não encontrado, digite o ID corretamente!")
            print("-" * 50)
            return False
        
        self.assinantes.remove(assinante)
        print("-" * 50)
        print("Assinante removido com sucesso!")
        print("-" * 50)
        return True