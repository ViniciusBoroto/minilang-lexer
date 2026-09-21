import unittest
from minilang.lexer import Lexer

#python -m unittest discover -s tests -v // comando para fazer o teste
class TestLexer(unittest.TestCase):

    
    def test_palavras_e_identificadores(self):
        lexer = Lexer("int intx")
        tokens, diagnosticos = lexer.scan_tokens()

        self.assertEqual(tokens[0].tipo, "KW_INT")   # int vira keyword
        self.assertEqual(tokens[1].tipo, "IDENT")    # intx vira identificador

    
    def test_numeros_e_operadores(self):
        lexer = Lexer("007 = ==")
        tokens, diagnosticos = lexer.scan_tokens()

        self.assertEqual(tokens[0].tipo, "INT_LITERAL")  # 007
        self.assertEqual(tokens[1].tipo, "ASSIGN")       # =
        self.assertEqual(tokens[2].tipo, "EQUAL_EQUAL")  # ==

    def test_comentario(self):
        lexer = Lexer("// comentario")
        tokens, diagnosticos = lexer.scan_tokens()

        self.assertEqual(len(tokens), 1)
        self.assertEqual(tokens[0].tipo, "EOF")  # Ignora o comentário e gera só o EOF

    # 4. Teste de Símbolo Inválido (Erro)
    def test_caractere_invalido(self):
        lexer = Lexer("@x")
        tokens, diagnosticos = lexer.scan_tokens()

        self.assertEqual(len(diagnosticos), 1)        # Registrou 1 erro
        self.assertEqual(diagnosticos[0].simbolo, "@")  # O erro foi o @
        self.assertEqual(tokens[0].tipo, "IDENT")      # O x depois continua normal

    # 5. Teste de Posição (Linha e Coluna)
    def test_posicao(self):
        lexer = Lexer("int\n  x")
        tokens, diagnosticos = lexer.scan_tokens()

        self.assertEqual(tokens[0].linha, 1)   # int na linha 1
        self.assertEqual(tokens[1].linha, 2)   # x na linha 2
        self.assertEqual(tokens[1].coluna, 3)  # x na coluna 3 (2 espaços)


if __name__ == "__main__":
    unittest.main()

