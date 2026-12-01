import unittest

from apoio import texto_ri, gerar_ri


class TestesBloco2RI(unittest.TestCase):

    def test_exemplo_do_enunciado(self):
        esperado = "\n".join([
            "  s0 = 0",
            "  t1 = 3 * 4",
            "  t2 = 2 + t1",
            "  s0 = t2",
            "  PRINT s0",
        ])
        self.assertEqual(texto_ri("int x;\nx = 2 + 3 * 4;\nprint(x);"), esperado)

    def test_bool_e_memoria(self):
        g = gerar_ri("bool b; b = 1 < 2; print(b AND true);")
        self.assertEqual(g.tipos, ["bool", "bool", "bool"])
        self.assertEqual(g.codigo[0][2], ("const", "bool", False))

    def test_bloco_e_sombreamento_usam_posicoes_diferentes(self):
        g = gerar_ri("int x; { bool x; x = true; } x = 1;")
        self.assertEqual(g.tipos, ["int", "bool"])
        self.assertEqual(texto_ri("int x; { bool x; x = true; } x = 1;"),
                         "  s0 = 0\n  s1 = false\n  s1 = true\n  s0 = 1")


if __name__ == "__main__":
    unittest.main()
