from .ast import Declaracao, Atribuicao, Saida, Bloco, Se, Enquanto, Binaria, Inteiro, Booleano, Variavel

# Representacao intermediaria (RI): lista de tuplas.
#
#   ("copia", destino, operando, origem)          destino = operando
#   ("op", destino, operador, a, b, origem)       destino = a op b
#   ("rotulo", nome)                              L1:
#   ("goto", nome)                                GOTO L1
#   ("if_false", operando, nome)                  IF_FALSE operando GOTO L1
#   ("print", operando, origem)                   PRINT operando
#
# Um operando e ("const", tipo, valor) ou ("mem", posicao).
# Cada simbolo e cada temporario tem uma posicao propria na memoria.
# origem e (linha, coluna) no codigo-fonte.


class GeradorRI:
    def __init__(self):
        self.codigo = []
        self.tipos = []       # tipo de cada posicao da memoria
        self.nomes = []       # nome de cada posicao (s0, t1...), so para imprimir
        self.posicoes = {}    # simbolo -> posicao
        self.qtd_temp = 0
        self.qtd_rotulos = 0

    def gerar(self, programa):
        for cmd in programa.comandos:
            self.comando(cmd)
        return self.codigo

    def nova_posicao(self, nome, tipo):
        self.tipos.append(tipo)
        self.nomes.append(nome)
        return len(self.tipos) - 1

    def posicao_do_simbolo(self, simbolo):
        if simbolo not in self.posicoes:
            self.posicoes[simbolo] = self.nova_posicao(simbolo.id, simbolo.tipo)
        return self.posicoes[simbolo]

    def novo_temp(self, tipo):
        self.qtd_temp += 1
        return self.nova_posicao(f"t{self.qtd_temp}", tipo)

    def novo_rotulo(self):
        self.qtd_rotulos += 1
        return f"L{self.qtd_rotulos}"

    def comando(self, no):
        if isinstance(no, Declaracao):
            # toda vez que a declaracao executa, a variavel volta para o valor padrao
            pos = self.posicao_do_simbolo(no.simbolo)
            padrao = ("const", "int", 0) if no.tipo == "int" else ("const", "bool", False)
            self.codigo.append(("copia", pos, padrao, (no.linha, no.coluna)))

        elif isinstance(no, Atribuicao):
            valor = self.expressao(no.expressao)
            pos = self.posicao_do_simbolo(no.simbolo)
            self.codigo.append(("copia", pos, valor, (no.linha, no.coluna)))

        elif isinstance(no, Saida):
            valor = self.expressao(no.expressao)
            self.codigo.append(("print", valor, (no.linha, no.coluna)))

        elif isinstance(no, Bloco):
            for cmd in no.comandos:
                self.comando(cmd)

        elif isinstance(no, Se):
            cond = self.expressao(no.condicao)
            fim = self.novo_rotulo()
            if no.senao is None:
                self.codigo.append(("if_false", cond, fim))
                self.comando(no.entao)
                self.codigo.append(("rotulo", fim))
            else:
                senao = self.novo_rotulo()
                self.codigo.append(("if_false", cond, senao))
                self.comando(no.entao)
                self.codigo.append(("goto", fim))
                self.codigo.append(("rotulo", senao))
                self.comando(no.senao)
                self.codigo.append(("rotulo", fim))

        elif isinstance(no, Enquanto):
            inicio = self.novo_rotulo()
            fim = self.novo_rotulo()
            self.codigo.append(("rotulo", inicio))
            cond = self.expressao(no.condicao)
            self.codigo.append(("if_false", cond, fim))
            self.comando(no.corpo)
            self.codigo.append(("goto", inicio))
            self.codigo.append(("rotulo", fim))

    # devolve o operando onde fica o resultado da expressao
    def expressao(self, no):
        if isinstance(no, Inteiro):
            return ("const", "int", no.valor)
        if isinstance(no, Booleano):
            return ("const", "bool", no.valor)
        if isinstance(no, Variavel):
            return ("mem", self.posicao_do_simbolo(no.simbolo))
        if isinstance(no, Binaria):
            a = self.expressao(no.esquerda)
            b = self.expressao(no.direita)
            destino = self.novo_temp(no.tipo)
            self.codigo.append(("op", destino, no.operador, a, b, (no.linha, no.coluna)))
            return ("mem", destino)


def mostrar_operando(operando, nomes):
    if operando[0] == "mem":
        return nomes[operando[1]]
    if operando[1] == "bool":
        return "true" if operando[2] else "false"
    return str(operando[2])


def mostrar_ri(codigo, nomes):
    linhas = []
    for inst in codigo:
        if inst[0] == "copia":
            linhas.append(f"  {nomes[inst[1]]} = {mostrar_operando(inst[2], nomes)}")
        elif inst[0] == "op":
            a = mostrar_operando(inst[3], nomes)
            b = mostrar_operando(inst[4], nomes)
            linhas.append(f"  {nomes[inst[1]]} = {a} {inst[2]} {b}")
        elif inst[0] == "rotulo":
            linhas.append(f"{inst[1]}:")
        elif inst[0] == "goto":
            linhas.append(f"  GOTO {inst[1]}")
        elif inst[0] == "if_false":
            linhas.append(f"  IF_FALSE {mostrar_operando(inst[1], nomes)} GOTO {inst[2]}")
        elif inst[0] == "print":
            linhas.append(f"  PRINT {mostrar_operando(inst[1], nomes)}")
    return "\n".join(linhas)
