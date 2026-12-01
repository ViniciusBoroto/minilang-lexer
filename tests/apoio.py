from minilang.lexer import Lexer
from minilang.parser import Parser
from minilang.semantico import Semantico
from minilang.ri import GeradorRI, mostrar_ri


def analisar(fonte):
    tokens, _ = Lexer(fonte).scan_tokens()
    ast = Parser(tokens).programa()
    sem = Semantico()
    erros = sem.analisar(ast)
    return ast, erros


def gerar_ri(fonte):
    ast, erros = analisar(fonte)
    assert erros == [], erros
    g = GeradorRI()
    g.gerar(ast)
    return g


def texto_ri(fonte):
    g = gerar_ri(fonte)
    return mostrar_ri(g.codigo, g.nomes)
