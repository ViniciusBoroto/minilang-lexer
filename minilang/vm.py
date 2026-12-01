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


# BLOCO 6: divisao inteira truncando em direcao a zero, sem usar float. (0 - 7) / 2 == -3
def dividir(a, b):
    raise NotImplementedError("bloco 6")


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
        raise NotImplementedError("bloco 5")

    # BLOCO 6: calcula a op b conferindo os tipos (use tipo_do_valor).
    # ADD SUB MUL DIV: int e int -> int (DIV usa dividir e da erro com b == 0)
    # LT LE GT GE: int e int -> bool | EQ NE: mesmo tipo -> bool | AND OR: bool e bool -> bool
    def operacao(self, op, a, b, onde):
        raise NotImplementedError("bloco 6")
