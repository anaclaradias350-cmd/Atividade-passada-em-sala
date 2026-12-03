class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = nome
        self.__preco = 0.0
        self.__estoque = 0
        self.set_preco(preco)
        self.set_estoque(estoque)


    def get_nome(self):
        return self.__nome


    def get_preco(self):
        return self.__preco


    def get_estoque(self):
        return self.__estoque


    def set_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("Preço não pode ser negativo.")


    def set_estoque(self, qtd):
        if qtd >= 0:
            self.__estoque = qtd
        else:
            print("Estoque não pode ser negativo.")


    def exibir(self):
        print(f"Produto: {self.get_nome()}")
        print(f"Preço: R$ {self.get_preco():.2f}")
        print(f"Estoque: {self.get_estoque()} unidades")


p = Produto("Celular", 1500.00, 10)
p.exibir()

from datetime import date
class ProdutoPerecivel(Produto):        #herda de Produto
    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade


    def get_data_validade(self):
        return self.__validade


    def set_data_validade(self, data):
        if insistance(data, hora):     #valida o tipo
            self.__validade = data
        else:
            print("data_validade deve ser um objeto date (aaaa, mm, dd)")

    def esta_vencido (self):
        #Retorna True se o produto está vencido
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__validade}")
        if self.esta_vencido():
            print("Produto vencido!")
        else:
            print("Produto dentro do prazo!")

    def esta_vencido(self):
        return date.today() > self.__validade


    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__data_validade}")
        status = "Vencido" if self.esta_vencido() else "No prazo"
        print(f"Status:  (status)")


pp1 = ProdutoPerecivel("Macarrão", 55, 10, date(2026, 10, 20))
pp1.exibir()        