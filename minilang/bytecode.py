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
    raise NotImplementedError("bloco 4")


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
