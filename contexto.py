class Contexto:

    def __init__(self):
        self.memoria = {}

    def salvar(self, chave, valor):
        self.memoria[chave] = valor

    def obter(self, chave):
        return self.memoria.get(chave)