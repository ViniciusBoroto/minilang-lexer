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
    def __init__(self, nome):
        self.nome = nome

    def __repr__(self):
        return f"Declaracao({self.nome})"

    def __eq__(self, other):
        return isinstance(other, Declaracao) and self.nome == other.nome


class Atribuicao(NoAST):
    def __init__(self, nome, expressao):
        self.nome = nome
        self.expressao = expressao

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


class Binaria(NoAST):
    def __init__(self, operador, esquerda, direita):
        self.operador = operador
        self.esquerda = esquerda
        self.direita = direita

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


class Variavel(NoAST):
    def __init__(self, nome):
        self.nome = nome

    def __repr__(self):
        return f"Variavel({self.nome})"

    def __eq__(self, other):
        return isinstance(other, Variavel) and self.nome == other.nome


def formatar_ast(no, nivel=0):
    indent = "  " * nivel
    if isinstance(no, Programa):
        linhas = [f"{indent}Programa"]
        for cmd in no.comandos:
            linhas.append(formatar_ast(cmd, nivel + 1))
        return "\n".join(linhas)
    elif isinstance(no, Declaracao):
        return f"{indent}Declaracao({no.nome})"
    elif isinstance(no, Atribuicao):
        return f"{indent}Atribuicao({no.nome})\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Saida):
        return f"{indent}Saida\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Binaria):
        return (
            f"{indent}Binaria({no.operador})\n"
            f"{formatar_ast(no.esquerda, nivel + 1)}\n"
            f"{formatar_ast(no.direita, nivel + 1)}"
        )
    elif isinstance(no, Inteiro):
        return f"{indent}Inteiro({no.valor})"
    elif isinstance(no, Variavel):
        return f"{indent}Variavel({no.nome})"
    return f"{indent}{repr(no)}"


def visualizar_ast(no, nivel=0):
    print(formatar_ast(no, nivel))
