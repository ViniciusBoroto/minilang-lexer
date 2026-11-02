import unittest


from minilang.lexer import Lexer
from minilang.parser import Parser, ParserError
from minilang.ast import (
    Programa,
    Declaracao,
    Atribuicao,
    Saida,
    Binaria,
    Inteiro,
    Variavel
)

#python -m unittest discover -s tests -v
#python -m unittest test_parser.py -v

class TestesParser(unittest.TestCase):

    
    def test_basico(self):
        texto = "int x; x = 10; print(x);"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        cmd1 = Declaracao("x")
        cmd2 = Atribuicao("x", Inteiro(10))
        cmd3 = Saida(Variavel("x"))
        arvore_esperada = Programa([cmd1, cmd2, cmd3])

        self.assertEqual(arvore_real, arvore_esperada)

  
    def test_subtracaoesquerda(self):
        texto = "print(10 - 3 - 2);"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        sub1 = Binaria("-", Inteiro(10), Inteiro(3))
        sub2 = Binaria("-", sub1, Inteiro(2))
        arvore_esperada = Programa([Saida(sub2)])

        self.assertEqual(arvore_real, arvore_esperada)

    
    def test_multiplicacaoprioridade(self):
        texto = "print(2 + 3 * 4);"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        mult = Binaria("*", Inteiro(3), Inteiro(4))
        soma = Binaria("+", Inteiro(2), mult)
        arvore_esperada = Programa([Saida(soma)])

        self.assertEqual(arvore_real, arvore_esperada)

   
    def test_quatroparenteses(self):
        texto = "print((2 + 3) * 4);"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        soma = Binaria("+", Inteiro(2), Inteiro(3))
        mult = Binaria("*", soma, Inteiro(4))
        arvore_esperada = Programa([Saida(mult)])

        self.assertEqual(arvore_real, arvore_esperada)

   
    def test_variaveisenumeros(self):
        texto = "int x; x = 5; print(x + 2 * x);"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        mult = Binaria("*", Inteiro(2), Variavel("x"))
        soma = Binaria("+", Variavel("x"), mult)
        arvore_esperada = Programa([
            Declaracao("x"),
            Atribuicao("x", Inteiro(5)),
            Saida(soma)
        ])

        self.assertEqual(arvore_real, arvore_esperada)

   
    def test_divisaoemultiplicacao(self):
        texto = "print(10 / 2 * 3);"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        div = Binaria("/", Inteiro(10), Inteiro(2))
        mult = Binaria("*", div, Inteiro(3))
        arvore_esperada = Programa([Saida(mult)])

        self.assertEqual(arvore_real, arvore_esperada)

   
    def test_errocontaincompleta(self):
        texto = "print(2 + );"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)

        with self.assertRaises(ParserError):
            parser.programa()

  
    def test_errosempontoevirgula(self):
        texto = "x = 10"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)

        with self.assertRaises(ParserError):
            parser.programa()

   
    def test_errocomandoinvalido(self):
        texto = "10 = x;"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)

        with self.assertRaises(ParserError):
            parser.programa()


if __name__ == "__main__":
    unittest.main()
