import unittest

from apoio import texto_ri


@unittest.skip("bloco 3 ainda nao feito")
class TestesBloco3Controle(unittest.TestCase):

    def test_if_sem_else(self):
        esperado = "\n".join([
            "  IF_FALSE true GOTO L1",
            "  PRINT 1",
            "L1:",
        ])
        self.assertEqual(texto_ri("if (true) { print(1); }"), esperado)

    def test_if_else(self):
        esperado = "\n".join([
            "  IF_FALSE false GOTO L2",
            "  PRINT 1",
            "  GOTO L1",
            "L2:",
            "  PRINT 2",
            "L1:",
        ])
        self.assertEqual(texto_ri("if (false) { print(1); } else { print(2); }"), esperado)

    def test_while_volta_para_a_condicao(self):
        esperado = "\n".join([
            "  s0 = 0",
            "L1:",
            "  t1 = s0 < 3",
            "  IF_FALSE t1 GOTO L2",
            "  t2 = s0 + 1",
            "  s0 = t2",
            "  GOTO L1",
            "L2:",
        ])
        self.assertEqual(texto_ri("int i; while (i < 3) { i = i + 1; }"), esperado)


if __name__ == "__main__":
    unittest.main()
