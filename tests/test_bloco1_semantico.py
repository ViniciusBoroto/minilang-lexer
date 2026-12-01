import unittest

from apoio import analisar


class TestesBloco1Semantico(unittest.TestCase):

    def test_programas_validos(self):
        casos = [
            "bool b; b = true AND (1 <= 2) OR (3 >= 4);",
            "print(1 != 2); print(true == false);",
            "int x; if (x > 0) { print(x); } else { print(0); }",
            "int i; while (i < 3) { i = i + 1; }",
        ]
        for fonte in casos:
            with self.subTest(fonte=fonte):
                self.assertEqual(analisar(fonte)[1], [])

    def test_erros(self):
        # (programa, posicao do primeiro erro)
        casos = [
            ("print(1 == true);", "1:9"),
            ("print(true AND 1);", "1:12"),
            ("print(true <= 1);", "1:12"),
            ("if (1) { print(7); }", "1:1"),
            ("while (1) { }", "1:1"),
            ("if (false) { print(y); }", "1:20"),
        ]
        for fonte, posicao in casos:
            with self.subTest(fonte=fonte):
                erros = analisar(fonte)[1]
                self.assertTrue(erros)
                self.assertTrue(erros[0].startswith(posicao + ":"), erros[0])

    def test_destino_e_expressao_independentes(self):
        erros = analisar("z = y + 1;")[1]
        self.assertEqual([e.split(": ")[0] for e in erros], ["1:1", "1:5"])

    def test_sem_cascata(self):
        erros = analisar("print((y + 1) * 2 < 3 AND true);")[1]
        self.assertEqual(len(erros), 1)


if __name__ == "__main__":
    unittest.main()
