import unittest

from minilang.lexer import Lexer
from minilang.parser import Parser, ParserError
from minilang.ast import (
    Programa,
    Bloco,
    Declaracao,
    Atribuicao,
    Saida,
    Se,
    Enquanto,
    Para,
    Binaria,
    Inteiro,
    Variavel,
    formatar_ast,
)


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
        print(f"\n[OK] Teste Básico ({texto}):\n{formatar_ast(arvore_real)}")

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
        print(f"\n[OK] Teste Associatividade à Esquerda ({texto}):\n{formatar_ast(arvore_real)}")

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
        print(f"\n[OK] Teste Prioridade Multiplicação ({texto}):\n{formatar_ast(arvore_real)}")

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
        print(f"\n[OK] Teste Parênteses Invertendo Precedência ({texto}):\n{formatar_ast(arvore_real)}")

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
        print(f"\n[OK] Teste Variáveis e Números ({texto}):\n{formatar_ast(arvore_real)}")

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
        print(f"\n[OK] Teste Divisão e Multiplicação ({texto}):\n{formatar_ast(arvore_real)}")

    def test_comando_if(self):
        texto = "if (x < 10) { print(x); }"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        cond = Binaria("<", Variavel("x"), Inteiro(10))
        corpo = Bloco([Saida(Variavel("x"))])
        arvore_esperada = Programa([Se(cond, corpo)])

        self.assertEqual(arvore_real, arvore_esperada)
        print(f"\n[OK] Teste Comando If ({texto}):\n{formatar_ast(arvore_real)}")

    def test_comando_if_else(self):
        texto = "if (x == 10) { print(1); } else { print(0); }"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        cond = Binaria("==", Variavel("x"), Inteiro(10))
        entao = Bloco([Saida(Inteiro(1))])
        senao = Bloco([Saida(Inteiro(0))])
        arvore_esperada = Programa([Se(cond, entao, senao)])

        self.assertEqual(arvore_real, arvore_esperada)
        print(f"\n[OK] Teste Comando If/Else ({texto}):\n{formatar_ast(arvore_real)}")

    def test_comando_while(self):
        texto = "while (x < 10) { x = x + 1; }"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        cond = Binaria("<", Variavel("x"), Inteiro(10))
        corpo = Bloco([Atribuicao("x", Binaria("+", Variavel("x"), Inteiro(1)))])
        arvore_esperada = Programa([Enquanto(cond, corpo)])

        self.assertEqual(arvore_real, arvore_esperada)
        print(f"\n[OK] Teste Comando While ({texto}):\n{formatar_ast(arvore_real)}")

    def test_comando_for(self):
        texto = "for (i = 0; i < 5; i = i + 1) { print(i); }"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)
        arvore_real = parser.programa()

        ini = Atribuicao("i", Inteiro(0))
        cond = Binaria("<", Variavel("i"), Inteiro(5))
        inc = Atribuicao("i", Binaria("+", Variavel("i"), Inteiro(1)))
        corpo = Bloco([Saida(Variavel("i"))])
        arvore_esperada = Programa([Para(ini, cond, inc, corpo)])

        self.assertEqual(arvore_real, arvore_esperada)
        print(f"\n[OK] Teste Comando For ({texto}):\n{formatar_ast(arvore_real)}")

    def test_errocontaincompleta(self):
        texto = "print(2 + );"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)

        with self.assertRaises(ParserError) as ctx:
            parser.programa()
        erro = ctx.exception
        print(f"\n[OK] Diagnóstico de Erro ({texto}):\n  Erro sintático em {erro.token.linha}:{erro.token.coluna} - {erro.mensagem}\n  Token encontrado: {erro.token.tipo}({repr(erro.token.lexema)})")

    def test_errosempontoevirgula(self):
        texto = "x = 10"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)

        with self.assertRaises(ParserError) as ctx:
            parser.programa()
        erro = ctx.exception
        print(f"\n[OK] Diagnóstico de Erro ({texto}):\n  Erro sintático em {erro.token.linha}:{erro.token.coluna} - {erro.mensagem}\n  Token encontrado: {erro.token.tipo}({repr(erro.token.lexema)})")

    def test_errocomandoinvalido(self):
        texto = "10 = x;"
        lexer = Lexer(texto)
        tokens, erros = lexer.scan_tokens()
        parser = Parser(tokens)

        with self.assertRaises(ParserError) as ctx:
            parser.programa()
        erro = ctx.exception
        print(f"\n[OK] Diagnóstico de Erro ({texto}):\n  Erro sintático em {erro.token.linha}:{erro.token.coluna} - {erro.mensagem}\n  Token encontrado: {erro.token.tipo}({repr(erro.token.lexema)})")


if __name__ == "__main__":
    unittest.main()
