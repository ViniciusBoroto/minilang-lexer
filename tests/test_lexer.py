import unittest
from minilang.lexer import Lexer

def tipos(source):
    toks, _ = Lexer(source).scan_tokens()
    return [(t.tipo, t.lexema) for t in toks]

class TestLexer(unittest.TestCase):
    def test_palavras_e_ident(self):
        self.assertEqual(tipos("int intx ifx while"), [("KW_INT", "int"), ("IDENT", "intx"), ("IDENT", "ifx"), ("KW_WHILE", "while"), ("EOF", "")])
    def test_inteiros_e_sinais(self):
        self.assertEqual(tipos("007 -10 +7"), [("INT_LITERAL", "007"), ("MINUS", "-"), ("INT_LITERAL", "10"), ("PLUS", "+"), ("INT_LITERAL", "7"), ("EOF", "")])
    def test_iguais(self): 
        self.assertEqual(tipos("= == ==="), [("ASSIGN", "="), ("EQUAL_EQUAL", "=="), ("EQUAL_EQUAL", "=="), ("ASSIGN", "="), ("EOF", "")])
    def test_exclamacao_invalida(self):
        toks, diags = Lexer("!= ! <==").scan_tokens()
        self.assertEqual(toks[0].tipo, "BANG_EQUAL")
        self.assertEqual(len(diags), 1)
    def test_comentario_vazio(self):
        self.assertEqual(tipos("//"), [("EOF", "")])
    def test_posicao(self):
        toks, _ = Lexer("int\n  valor").scan_tokens()
        self.assertEqual((toks[0].linha, toks[0].coluna), (1, 1))
        self.assertEqual((toks[1].linha, toks[1].coluna), (2, 3))
    def test_arroba(self):
        toks, diags = Lexer("@x").scan_tokens()
        self.assertEqual(len(diags), 1)
        self.assertEqual(toks[0].tipo, "IDENT")

if __name__ == "__main__":
    unittest.main()
