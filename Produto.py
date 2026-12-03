from datetime import date
from Classe Produto import Produto

class ProdutoPerecivel(Produto):            # Herda da classe Produto
    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade

    def get_validade(self):
        return self.__validade

    def set_validade(self, data):
        if isinstance(data, date):
            self.__validade = data
        else:
            print("Data de validade inválida. Deve ser um objeto do tipo date.")