import unittest

from minilang.lexer import Lexer
from minilang.parser import Parser, ParserError
from minilang.ast import Se, Enquanto, Binaria, Booleano, Inteiro, Variavel, Saida, Bloco


def parse(fonte):
    tokens, erros = Lexer(fonte).scan_tokens()
    assert erros == []
    return Parser(tokens).programa()


class TestesBaseSintaxe(unittest.TestCase):

    def test_tokens_novos(self):
        tokens, _ = Lexer("true false AND OR ANDx trueValue").scan_tokens()
        tipos = [t.tipo for t in tokens]
        self.assertEqual(tipos, ["BOOL_LITERAL", "BOOL_LITERAL", "AND", "OR", "IDENT", "IDENT", "EOF"])

    def test_precedencia_or_and(self):
        p = parse("print(true OR false AND false);")
        esperado = Binaria("OR", Booleano(True), Binaria("AND", Booleano(False), Booleano(False)))
        self.assertEqual(p.comandos[0], Saida(esperado))

    def test_comparacao_dentro_da_igualdade(self):
        p = parse("print(1 < 2 == true);")
        esperado = Binaria("==", Binaria("<", Inteiro(1), Inteiro(2)), Booleano(True))
        self.assertEqual(p.comandos[0], Saida(esperado))

    def test_if_else_e_while(self):
        p = parse("if (x) { print(1); } else { } while (x) { }")
        self.assertEqual(p.comandos[0], Se(Variavel("x"), Bloco([Saida(Inteiro(1))]), Bloco([])))
        self.assertEqual(p.comandos[1], Enquanto(Variavel("x"), Bloco([])))

    def test_erros_sintaticos(self):
        casos = [
            ("if (true) print(1);", "1:11"),
            ("int x = 2;", "1:7"),
            ("print(-7);", "1:7"),
            ("print(1 < 2 < 3);", "1:13"),
            ("print(true == false == false);", "1:21"),
        ]
        for fonte, posicao in casos:
            with self.subTest(fonte=fonte):
                with self.assertRaises(ParserError) as e:
                    parse(fonte)
                t = e.exception.token
                self.assertEqual(f"{t.linha}:{t.coluna}", posicao)


if __name__ == "__main__":
    unittest.main()
