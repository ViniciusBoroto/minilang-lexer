class Token:
    def __init__(self, tipo, lexema, linha, coluna):
        self.tipo = tipo
        self.lexema = lexema
        self.linha = linha
        self.coluna = coluna
    def __repr__(self):
        return self.tipo + "(" + repr(self.lexema) + ") em " + str(self.linha) + ":" + str(self.coluna)
class Diagnostic:
    def __init__(self, simbolo, linha, coluna, mensagem):
        self.simbolo = simbolo
        self.linha = linha
        self.coluna = coluna
        self.mensagem = mensagem
    def __repr__(self):
        return "Erro " + repr(self.simbolo) + " em " + str(self.linha) + ":" + str(self.coluna) + " - " + self.mensagem
