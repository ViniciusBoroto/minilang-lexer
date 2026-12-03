# Maquina virtual de pilha. So depende do bytecode (nao usa AST nem codigo-fonte).

LIMITE_PASSOS = 1000000


class ErroExecucao(Exception):
    def __init__(self, mensagem, origem=None):
        self.mensagem = mensagem
        self.origem = origem
        super().__init__(mensagem)

    def __str__(self):
        if self.origem:
            return f"{self.origem[0]}:{self.origem[1]}: {self.mensagem}"
        return self.mensagem


# em Python bool tambem e int (True + 1 == 2), entao comparamos o tipo exato
def tipo_do_valor(v):
    if type(v) is bool:
        return "bool"
    if type(v) is int:
        return "int"
    return "?"


def dividir(a, b):
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        return -q
    return q


class VM:
    def __init__(self, bytecode):
        if bytecode.get("versao") != 1:
            raise ErroExecucao(f"versao de bytecode nao suportada: {bytecode.get('versao')}")
        self.instrucoes = bytecode["instrucoes"]
        self.tipos = bytecode["memoria"]
        self.origem = bytecode.get("origem") or []

    # BLOCO 5: laco principal. Estado novo a cada chamada (pc = 0, pilha e memoria vazias).
    # Instrucoes: PUSH_INT, PUSH_BOOL, LOAD, STORE, JMP, JMP_FALSE, PRINT, HALT.
    # As operacoes (ADD, SUB, ..., AND, OR) tiram b e depois a da pilha e chamam self.operacao(op, a, b, onde).
    # Erros: instrucao invalida, posicao invalida, LOAD de posicao nao escrita, STORE com tipo errado,
    # pilha vazia, JMP_FALSE sem bool e LIMITE_PASSOS. Cada linha de saida vai para saida(texto).
    def executar(self, saida=print):
        pc = 0
        pilha = []
        memoria = [None] * len(self.tipos)
        passos = 0
        op = onde = None

        def tirar():
            if not pilha:
                raise ErroExecucao(f"pilha vazia em {op}", onde)
            return pilha.pop()

        while True:
            if pc < 0 or pc >= len(self.instrucoes):
                raise ErroExecucao(f"pc fora do programa: {pc}")
            op, arg = self.instrucoes[pc]
            onde = self.origem[pc] if pc < len(self.origem) else None

            passos += 1
            if passos > LIMITE_PASSOS:
                raise ErroExecucao("limite de passos excedido", onde)

            proximo = pc + 1

            if op == "PUSH_INT" or op == "PUSH_BOOL":
                pilha.append(arg)
            elif op == "LOAD":
                if type(arg) is not int or arg < 0 or arg >= len(memoria):
                    raise ErroExecucao(f"posicao de memoria invalida: {arg}", onde)
                if memoria[arg] is None:
                    raise ErroExecucao(f"posicao {arg} lida antes de ser escrita", onde)
                pilha.append(memoria[arg])
            elif op == "STORE":
                if type(arg) is not int or arg < 0 or arg >= len(memoria):
                    raise ErroExecucao(f"posicao de memoria invalida: {arg}", onde)
                valor = tirar()
                if tipo_do_valor(valor) != self.tipos[arg]:
                    raise ErroExecucao(f"posicao {arg} e {self.tipos[arg]}, recebeu {tipo_do_valor(valor)}", onde)
                memoria[arg] = valor
            elif op in ("ADD", "SUB", "MUL", "DIV", "LT", "LE", "GT", "GE", "EQ", "NE", "AND", "OR"):
                b = tirar()
                a = tirar()
                pilha.append(self.operacao(op, a, b, onde))
            elif op == "JMP":
                proximo = arg
            elif op == "JMP_FALSE":
                valor = tirar()
                if tipo_do_valor(valor) != "bool":
                    raise ErroExecucao("JMP_FALSE exige bool", onde)
                if valor is False:
                    proximo = arg
            elif op == "PRINT":
                valor = tirar()
                if tipo_do_valor(valor) == "bool":
                    saida("true" if valor else "false")
                else:
                    saida(str(valor))
            elif op == "HALT":
                return
            else:
                raise ErroExecucao(f"instrucao invalida: {op}", onde)

            pc = proximo

    def operacao(self, op, a, b, onde):
        ta = tipo_do_valor(a)
        tb = tipo_do_valor(b)

        if op in ("ADD", "SUB", "MUL", "DIV", "LT", "LE", "GT", "GE"):
            if ta != "int" or tb != "int":
                raise ErroExecucao(f"operacao {op} exige inteiros", onde)
            if op == "ADD":
                return a + b
            if op == "SUB":
                return a - b
            if op == "MUL":
                return a * b
            if op == "DIV":
                if b == 0:
                    raise ErroExecucao("divisao por zero", onde)
                return dividir(a, b)
            if op == "LT":
                return a < b
            if op == "LE":
                return a <= b
            if op == "GT":
                return a > b
            return a >= b

        if op in ("EQ", "NE"):
            if ta != tb or ta == "?":
                raise ErroExecucao(f"operacao {op} exige operandos do mesmo tipo", onde)
            if op == "EQ":
                return a == b
            return a != b

        if op in ("AND", "OR"):
            if ta != "bool" or tb != "bool":
                raise ErroExecucao(f"operacao {op} exige booleanos", onde)
            if op == "AND":
                return a and b
            return a or b

        raise ErroExecucao(f"operacao invalida: {op}", onde)
