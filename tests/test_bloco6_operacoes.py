import unittest

from minilang.vm import VM, ErroExecucao, dividir

VM_VAZIA = VM({"versao": 1, "memoria": [], "instrucoes": [["HALT", None]]})


def op(nome, a, b):
    return VM_VAZIA.operacao(nome, a, b, [1, 1])


@unittest.skip("bloco 6 ainda nao feito")
class TestesBloco6Operacoes(unittest.TestCase):

    def test_divisao_trunca_para_zero(self):
        self.assertEqual(dividir(7, 2), 3)
        self.assertEqual(dividir(-7, 2), -3)
        self.assertEqual(dividir(7, -2), -3)
        self.assertEqual(dividir(-7, -2), 3)

    def test_aritmetica_na_ordem_certa(self):
        self.assertEqual(op("ADD", 2, 3), 5)
        self.assertEqual(op("SUB", 10, 3), 7)
        self.assertEqual(op("MUL", 4, 3), 12)
        self.assertEqual(op("DIV", 10, 3), 3)

    def test_relacionais_e_logicas(self):
        self.assertIs(op("LT", 1, 2), True)
        self.assertIs(op("LE", 2, 2), True)
        self.assertIs(op("GT", 1, 2), False)
        self.assertIs(op("GE", 1, 2), False)
        self.assertIs(op("EQ", True, True), True)
        self.assertIs(op("NE", 1, 2), True)
        self.assertIs(op("AND", True, False), False)
        self.assertIs(op("OR", True, False), True)

    def test_erros(self):
        casos = [("DIV", 1, 0), ("ADD", True, 1), ("LT", 1, False), ("EQ", 1, True), ("AND", 1, True)]
        for nome, a, b in casos:
            with self.subTest(op=nome, a=a, b=b):
                with self.assertRaises(ErroExecucao):
                    op(nome, a, b)

    def test_divisao_por_zero_aponta_a_origem(self):
        with self.assertRaises(ErroExecucao) as e:
            op("DIV", 1, 0)
        self.assertTrue(str(e.exception).startswith("1:1:"))


if __name__ == "__main__":
    unittest.main()
