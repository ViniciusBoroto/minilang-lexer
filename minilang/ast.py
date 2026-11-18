class NoAST:
    pass


class Programa(NoAST):
    def __init__(self, comandos):
        self.comandos = list(comandos)

    def __repr__(self):
        return f"Programa({self.comandos})"

    def __eq__(self, other):
        return isinstance(other, Programa) and self.comandos == other.comandos


class Declaracao(NoAST):
    def __init__(self, nome, tipo="int", linha=0, coluna=0):
        self.nome = nome
        self.tipo = tipo
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return f"Declaracao({self.nome})"

    def __eq__(self, other):
        return isinstance(other, Declaracao) and self.nome == other.nome and self.tipo == other.tipo


class Atribuicao(NoAST):
    def __init__(self, nome, expressao, linha=0, coluna=0):
        self.nome = nome
        self.expressao = expressao
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return f"Atribuicao({self.nome}, {self.expressao})"

    def __eq__(self, other):
        return isinstance(other, Atribuicao) and self.nome == other.nome and self.expressao == other.expressao


class Saida(NoAST):
    def __init__(self, expressao):
        self.expressao = expressao

    def __repr__(self):
        return f"Saida({self.expressao})"

    def __eq__(self, other):
        return isinstance(other, Saida) and self.expressao == other.expressao


class Bloco(NoAST):
    def __init__(self, comandos, linha=0, coluna=0):
        self.comandos = list(comandos)
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return f"Bloco({self.comandos})"

    def __eq__(self, other):
        return isinstance(other, Bloco) and self.comandos == other.comandos


class Binaria(NoAST):
    def __init__(self, operador, esquerda, direita, linha=0, coluna=0):
        self.operador = operador
        self.esquerda = esquerda
        self.direita = direita
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return f"Binaria({self.operador}, {self.esquerda}, {self.direita})"

    def __eq__(self, other):
        return (
            isinstance(other, Binaria)
            and self.operador == other.operador
            and self.esquerda == other.esquerda
            and self.direita == other.direita
        )


class Inteiro(NoAST):
    def __init__(self, valor):
        self.valor = int(valor)

    def __repr__(self):
        return f"Inteiro({self.valor})"

    def __eq__(self, other):
        return isinstance(other, Inteiro) and self.valor == other.valor


class Booleano(NoAST):
    def __init__(self, valor):
        self.valor = valor

    def __repr__(self):
        return f"Booleano({self.valor})"

    def __eq__(self, other):
        return isinstance(other, Booleano) and self.valor == other.valor


class Variavel(NoAST):
    def __init__(self, nome, linha=0, coluna=0):
        self.nome = nome
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return f"Variavel({self.nome})"

    def __eq__(self, other):
        return isinstance(other, Variavel) and self.nome == other.nome


# Mostra o tipo e o simbolo do no, se a analise semantica ja preencheu
def anotacao(no):
    texto = ""
    simbolo = getattr(no, "simbolo", None)
    if simbolo is not None:
        texto += f" -> {simbolo}"
    tipo = getattr(no, "tipo", None)
    if tipo is not None:
        texto += f": {tipo}"
    return texto


def formatar_ast(no, nivel=0):
    indent = "  " * nivel
    if isinstance(no, Programa):
        linhas = [f"{indent}Programa"]
        for cmd in no.comandos:
            linhas.append(formatar_ast(cmd, nivel + 1))
        return "\n".join(linhas)
    elif isinstance(no, Bloco):
        linhas = [f"{indent}Bloco"]
        for cmd in no.comandos:
            linhas.append(formatar_ast(cmd, nivel + 1))
        return "\n".join(linhas)
    elif isinstance(no, Declaracao):
        return f"{indent}Declaracao({no.nome}){anotacao(no)}"
    elif isinstance(no, Atribuicao):
        return f"{indent}Atribuicao({no.nome}){anotacao(no)}\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Saida):
        return f"{indent}Saida\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Binaria):
        return (
            f"{indent}Binaria({no.operador}){anotacao(no)}\n"
            f"{formatar_ast(no.esquerda, nivel + 1)}\n"
            f"{formatar_ast(no.direita, nivel + 1)}"
        )
    elif isinstance(no, Inteiro):
        return f"{indent}Inteiro({no.valor}){anotacao(no)}"
    elif isinstance(no, Booleano):
        return f"{indent}Booleano({no.valor}){anotacao(no)}"
    elif isinstance(no, Variavel):
        return f"{indent}Variavel({no.nome}){anotacao(no)}"
    return f"{indent}{repr(no)}"


def visualizar_ast(no, nivel=0):
    print(formatar_ast(no, nivel))
