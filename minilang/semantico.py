from .ast import Declaracao, Atribuicao, Saida, Bloco, Se, Enquanto, Binaria, Inteiro, Booleano, Variavel


class Simbolo:
    def __init__(self, id, nome, tipo, linha, coluna):
        self.id = id
        self.nome = nome
        self.tipo = tipo
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return self.id


class Escopo:
    def __init__(self, numero, nome, pai):
        self.numero = numero
        self.nome = nome
        self.pai = pai
        self.simbolos = {}


class Semantico:
    def __init__(self):
        self.escopos = []
        self.atual = None
        self.erros = []
        self.qtd_simbolos = 0

    def erro(self, linha, coluna, mensagem):
        self.erros.append(f"{linha}:{coluna}: {mensagem}")

    def abrir_escopo(self, nome):
        escopo = Escopo(len(self.escopos), nome, self.atual)
        self.escopos.append(escopo)
        self.atual = escopo

    def fechar_escopo(self):
        self.atual = self.atual.pai

    # procura do escopo atual ate o global
    def buscar(self, nome):
        escopo = self.atual
        while escopo is not None:
            if nome in escopo.simbolos:
                return escopo.simbolos[nome]
            escopo = escopo.pai
        return None

    def analisar(self, programa):
        self.abrir_escopo("global")
        for cmd in programa.comandos:
            self.comando(cmd)
        self.fechar_escopo()
        return self.erros

    def comando(self, no):
        if isinstance(no, Declaracao):
            if no.nome in self.atual.simbolos:
                antigo = self.atual.simbolos[no.nome]
                self.erro(no.linha, no.coluna, f"'{no.nome}' ja foi declarado neste escopo (em {antigo.linha}:{antigo.coluna})")
                return
            simbolo = Simbolo(f"s{self.qtd_simbolos}", no.nome, no.tipo, no.linha, no.coluna)
            self.qtd_simbolos += 1
            self.atual.simbolos[no.nome] = simbolo
            no.simbolo = simbolo

        elif isinstance(no, Atribuicao):
            simbolo = self.buscar(no.nome)
            if simbolo is None:
                self.erro(no.linha, no.coluna, f"'{no.nome}' nao foi declarado")
            tipo_expr = self.expressao(no.expressao)
            if simbolo is None:
                return
            no.simbolo = simbolo
            if tipo_expr != "erro" and tipo_expr != simbolo.tipo:
                self.erro(no.linha, no.coluna, f"nao pode atribuir {tipo_expr} em '{no.nome}' que e {simbolo.tipo}")

        elif isinstance(no, Saida):
            self.expressao(no.expressao)

        elif isinstance(no, Bloco):
            self.abrir_escopo(f"bloco {no.linha}:{no.coluna}")
            for cmd in no.comandos:
                self.comando(cmd)
            self.fechar_escopo()

        elif isinstance(no, Se):
            self.checar_condicao(no, "if")
            self.comando(no.entao)
            if no.senao is not None:
                self.comando(no.senao)

        elif isinstance(no, Enquanto):
            self.checar_condicao(no, "while")
            self.comando(no.corpo)

    def checar_condicao(self, no, nome):
        tipo = self.expressao(no.condicao)
        if tipo != "erro" and tipo != "bool":
            self.erro(no.linha, no.coluna, f"a condicao do {nome} precisa ser bool, recebeu {tipo}")

    def expressao(self, no):
        if isinstance(no, Inteiro):
            no.tipo = "int"

        elif isinstance(no, Booleano):
            no.tipo = "bool"

        elif isinstance(no, Variavel):
            simbolo = self.buscar(no.nome)
            if simbolo is None:
                self.erro(no.linha, no.coluna, f"'{no.nome}' nao foi declarado")
                no.tipo = "erro"
            else:
                no.simbolo = simbolo
                no.tipo = simbolo.tipo

        elif isinstance(no, Binaria):
            esq = self.expressao(no.esquerda)
            dir = self.expressao(no.direita)
            if esq == "erro" or dir == "erro":
                # o erro ja foi mostrado antes, nao repete
                no.tipo = "erro"
            elif no.operador in ["+", "-", "*", "/"]:
                no.tipo = self.checar_operandos(no, esq, dir, "int", "int")
            elif no.operador in ["<", "<=", ">", ">="]:
                no.tipo = self.checar_operandos(no, esq, dir, "int", "bool")
            elif no.operador in ["AND", "OR"]:
                no.tipo = self.checar_operandos(no, esq, dir, "bool", "bool")
            elif no.operador in ["==", "!="]:
                no.tipo = "bool"
                if esq != dir:
                    self.erro(no.linha, no.coluna, f"'{no.operador}' precisa de dois valores do mesmo tipo, recebeu {esq} e {dir}")
                    no.tipo = "erro"

        return no.tipo

    # os dois lados precisam ser do tipo `entrada`; o resultado e do tipo `saida`
    def checar_operandos(self, no, esq, dir, entrada, saida):
        if esq != entrada or dir != entrada:
            self.erro(no.linha, no.coluna, f"'{no.operador}' precisa de {entrada} e {entrada}, recebeu {esq} e {dir}")
            return "erro"
        return saida


def mostrar_tabelas(escopos):
    linhas = []
    for escopo in escopos:
        linhas.append(f"Escopo {escopo.numero} ({escopo.nome})")
        if not escopo.simbolos:
            linhas.append("  vazio")
        for s in escopo.simbolos.values():
            linhas.append(f"  {s.id}  {s.nome}  {s.tipo}  {s.linha}:{s.coluna}")
    return "\n".join(linhas)
