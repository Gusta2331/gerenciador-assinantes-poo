from assinante import Assinante
import assinante

class PlataformaStreaming():
    def __init__(self):
        self.assinantes = []
        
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