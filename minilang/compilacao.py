from .lexer import Lexer
from .parser import Parser, ParserError
from .semantico import Semantico
from .ri import GeradorRI
from .bytecode import gerar_bytecode


class Compilacao:
    """Guarda o resultado de cada etapa, para poder mostrar depois."""

    def __init__(self):
        self.tokens = []
        self.ast = None
        self.semantico = None
        self.ri = None
        self.gerador_ri = None
        self.bytecode = None
        self.erros = []   # lista de (fase, mensagem)

    def ok(self):
        return not self.erros


def compilar(fonte):
    c = Compilacao()

    # lexico: varre tudo, mas se tiver erro nao chama o parser
    c.tokens, diagnosticos = Lexer(fonte).scan_tokens()
    for d in diagnosticos:
        c.erros.append(("lexico", f"{d.linha}:{d.coluna}: simbolo invalido {d.simbolo!r}"))
    if c.erros:
        return c

    # sintatico: para no primeiro erro
    try:
        c.ast = Parser(c.tokens).programa()
    except ParserError as e:
        t = e.token
        c.erros.append(("sintatico", f"{t.linha}:{t.coluna}: {e.mensagem} (encontrado {t.tipo} {t.lexema!r})"))
        return c

    # semantico: junta todos os erros independentes
    c.semantico = Semantico()
    for msg in c.semantico.analisar(c.ast):
        c.erros.append(("semantico", msg))
    if c.erros:
        return c

    c.gerador_ri = GeradorRI()
    c.ri = c.gerador_ri.gerar(c.ast)
    c.bytecode = gerar_bytecode(c.ri, c.gerador_ri.tipos)
    return c


def mostrar_etapas(c):
    from .ast import formatar_ast
    from .semantico import mostrar_tabelas
    from .ri import mostrar_ri
    from .bytecode import mostrar_bytecode

    print("--- TOKENS ---")
    for t in c.tokens:
        print(f'{t.tipo}("{t.lexema}") {t.linha}:{t.coluna}')
    if c.ast is None:
        return
    print("\n--- SIMBOLOS ---")
    print(mostrar_tabelas(c.semantico.escopos))
    print("\n--- AST ANOTADA ---")
    print(formatar_ast(c.ast))
    if c.ri is None:
        return
    print("\n--- RI ---")
    print(mostrar_ri(c.ri, c.gerador_ri.nomes))
    print("\n--- MEMORIA ---")
    for i, tipo in enumerate(c.gerador_ri.tipos):
        print(f"{i}: {c.gerador_ri.nomes[i]} {tipo}")
    print("\n--- BYTECODE ---")
    print(mostrar_bytecode(c.bytecode))
