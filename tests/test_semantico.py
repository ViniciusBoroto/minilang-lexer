import unittest

from minilang.lexer import Lexer
from minilang.parser import Parser
from minilang.semantico import Semantico


def analisar(texto):
    tokens, _ = Lexer(texto).scan_tokens()
    ast = Parser(tokens).programa()
    return Semantico().analisar(ast)


class TestesSemantico(unittest.TestCase):

    def test_programa_sem_erros(self):
        erros = analisar("int x; bool b; x = 1; b = x > 0; print(x);")
        self.assertEqual(erros, [])

    def test_atividade_do_slide(self):
        texto = open("examples/semantico_atividade.min", encoding="utf-8").read()
        erros = analisar(texto)
        self.assertEqual(len(erros), 4)
        self.assertTrue(erros[0].startswith("8:20"))
        self.assertTrue(erros[1].startswith("9:5"))
        self.assertTrue(erros[2].startswith("11:7"))
        self.assertTrue(erros[3].startswith("12:5"))

    def test_sombreamento(self):
        erros = analisar("int x; { bool x; x = true; } x = 5;")
        self.assertEqual(erros, [])


if __name__ == "__main__":
    unittest.main()
