import json

VERSAO = 1

OPCODES = {
    "+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV",
    "<": "LT", "<=": "LE", ">": "GT", ">=": "GE",
    "==": "EQ", "!=": "NE",
    "AND": "AND", "OR": "OR",
}

# BLOCO 4: traduz a RI para bytecode e devolve o dicionario do formato abaixo.
#
#   {"versao": 1, "instrucoes": [[op, arg], ...], "memoria": [tipos], "origem": [[linha, coluna] ou None, ...]}
#
# Como traduzir cada instrucao da RI (carregar = LOAD k, PUSH_INT n ou PUSH_BOOL b):
#   copia     -> carregar operando, STORE destino
#   op        -> carregar a, carregar b, OPCODES[operador], STORE destino
#   if_false  -> carregar operando, JMP_FALSE rotulo
#   goto      -> JMP rotulo
#   print     -> carregar operando, PRINT
#   rotulo    -> nao gera instrucao, so guarda o indice da proxima instrucao
# No final sempre HALT.
# 1a passagem: gera tudo com o nome do rotulo nos saltos. 2a passagem: troca o nome pelo indice.
# A origem do operador (linha, coluna) vai na instrucao do opcode, para a VM apontar divisao por zero.
def gerar_bytecode(codigo_ri, tipos_memoria):
    instrucoes = []
    origem = []
    rotulos = {}

    def emitir(op, arg=None, onde=None):
        instrucoes.append([op, arg])
        origem.append(list(onde) if onde else None)

    def carregar_operando(operando, onde=None):
        if operando[0] == "mem":
            emitir("LOAD", operando[1])
        elif operando[1] == "int":
            emitir("PUSH_INT", operando[2], onde)
        else:
            emitir("PUSH_BOOL", operando[2], onde)

    for inst in codigo_ri:
        tipo = inst[0]

        if tipo == "rotulo":
            rotulos[inst[1]] = len(instrucoes)
        elif tipo == "copia":
            _, destino, operando, onde = inst
            carregar_operando(operando, onde)
            emitir("STORE", destino, onde)
        elif tipo == "op":
            _, destino, operador, a, b, onde = inst
            carregar_operando(a)
            carregar_operando(b)
            emitir(OPCODES[operador], None, onde)
            emitir("STORE", destino, onde)
        elif tipo == "if_false":
            _, operando, rotulo = inst
            carregar_operando(operando)
            emitir("JMP_FALSE", rotulo)
        elif tipo == "goto":
            emitir("JMP", inst[1])
        elif tipo == "print":
            _, operando, onde = inst
            carregar_operando(operando)
            emitir("PRINT", None, onde)

    emitir("HALT")

    for instrucao in instrucoes:
        if instrucao[0] in ("JMP", "JMP_FALSE"):
            instrucao[1] = rotulos[instrucao[1]]

    return {
        "versao": VERSAO,
        "instrucoes": instrucoes,
        "memoria": list(tipos_memoria),
        "origem": origem,
    }


def salvar(bytecode, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(bytecode, f, indent=1)


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def mostrar_bytecode(bytecode):
    linhas = []
    for i, (op, arg) in enumerate(bytecode["instrucoes"]):
        if arg is None:
            linhas.append(f"{i:3}  {op}")
        elif op == "PUSH_BOOL":
            linhas.append(f"{i:3}  {op} {'true' if arg else 'false'}")
        else:
            linhas.append(f"{i:3}  {op} {arg}")
    return "\n".join(linhas)
