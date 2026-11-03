class NoAST:
    pass


class Programa(NoAST):
    def __init__(self, comandos):
        self.comandos = list(comandos)

    def __repr__(self):
        return f"Programa({self.comandos})"

    def __eq__(self, other):
        return isinstance(other, Programa) and self.comandos == other.comandos


class Bloco(NoAST):
    def __init__(self, comandos):
        self.comandos = list(comandos)

    def __repr__(self):
        return f"Bloco({self.comandos})"

    def __eq__(self, other):
        return isinstance(other, Bloco) and self.comandos == other.comandos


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
        return (
            isinstance(other, Atribuicao)
            and self.nome == other.nome
            and self.expressao == other.expressao
        )


class Saida(NoAST):
    def __init__(self, expressao):
        self.expressao = expressao

    def __repr__(self):
        return f"Saida({self.expressao})"

    def __eq__(self, other):
        return isinstance(other, Saida) and self.expressao == other.expressao


class Se(NoAST):
    def __init__(self, condicao, entao, senao=None):
        self.condicao = condicao
        self.entao = entao
        self.senao = senao

    def __repr__(self):
        return f"Se({self.condicao}, {self.entao}, {self.senao})"

    def __eq__(self, other):
        return (
            isinstance(other, Se)
            and self.condicao == other.condicao
            and self.entao == other.entao
            and self.senao == other.senao
        )


class Enquanto(NoAST):
    def __init__(self, condicao, corpo):
        self.condicao = condicao
        self.corpo = corpo

    def __repr__(self):
        return f"Enquanto({self.condicao}, {self.corpo})"

    def __eq__(self, other):
        return (
            isinstance(other, Enquanto)
            and self.condicao == other.condicao
            and self.corpo == other.corpo
        )


class Para(NoAST):
    def __init__(self, inicializacao, condicao, incremento, corpo):
        self.inicializacao = inicializacao
        self.condicao = condicao
        self.incremento = incremento
        self.corpo = corpo

    def __repr__(self):
        return f"Para({self.inicializacao}, {self.condicao}, {self.incremento}, {self.corpo})"

    def __eq__(self, other):
        return (
            isinstance(other, Para)
            and self.inicializacao == other.inicializacao
            and self.condicao == other.condicao
            and self.incremento == other.incremento
            and self.corpo == other.corpo
        )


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
    elif isinstance(no, Bloco):
        linhas = [f"{indent}Bloco"]
        for cmd in no.comandos:
            linhas.append(formatar_ast(cmd, nivel + 1))
        return "\n".join(linhas)
    elif isinstance(no, Declaracao):
        return f"{indent}Declaracao({no.nome})"
    elif isinstance(no, Atribuicao):
        return f"{indent}Atribuicao({no.nome})\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Saida):
        return f"{indent}Saida\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Se):
        linhas = [
            f"{indent}Se",
            f"{indent}  Condicao:\n{formatar_ast(no.condicao, nivel + 2)}",
            f"{indent}  Entao:\n{formatar_ast(no.entao, nivel + 2)}",
        ]
        if no.senao:
            linhas.append(f"{indent}  Senao:\n{formatar_ast(no.senao, nivel + 2)}")
        return "\n".join(linhas)
    elif isinstance(no, Enquanto):
        return (
            f"{indent}Enquanto\n"
            f"{indent}  Condicao:\n"
            f"{formatar_ast(no.condicao, nivel + 2)}\n"
            f"{indent}  Corpo:\n"
            f"{formatar_ast(no.corpo, nivel + 2)}"
        )
    elif isinstance(no, Para):
        linhas = [f"{indent}Para"]
        if no.inicializacao:
            linhas.append(f"{indent}  Inicializacao:\n{formatar_ast(no.inicializacao, nivel + 2)}")
        if no.condicao:
            linhas.append(f"{indent}  Condicao:\n{formatar_ast(no.condicao, nivel + 2)}")
        if no.incremento:
            linhas.append(f"{indent}  Incremento:\n{formatar_ast(no.incremento, nivel + 2)}")
        linhas.append(f"{indent}  Corpo:\n{formatar_ast(no.corpo, nivel + 2)}")
        return "\n".join(linhas)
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
