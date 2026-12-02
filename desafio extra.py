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

# Exemplo de uso / Instanciação (linhas inferiores):
p = Produto("Celular", 1500.00, 10)
p.exibir()

class Pessoa:
    def __init__(self, nome):
        self._nome = ""
        self.set_nome(nome)

    def get_nome(self):
        return self._nome

    def set_nome(self, valor):
        if len(valor) < 2 or len(valor) > 100:
            print("Nome inválido! Deve ter entre 2 e 100 caracteres.")
            return
        self._nome = valor


p = Pessoa("Ana")
print(p.get_nome())

p.set_nome("")
print(p.get_nome())

p.set_nome("A" * 100)
print(p.get_nome())

p.set_nome ("Maria")
print(p.get_nome())