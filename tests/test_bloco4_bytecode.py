import unittest

from minilang.bytecode import gerar_bytecode


@unittest.skip("bloco 4 ainda nao feito")
class TestesBloco4Bytecode(unittest.TestCase):

    def test_exemplo_do_enunciado(self):
        # RI de: int x; x = 2 + 3 * 4; print(x);
        ri = [
            ("copia", 0, ("const", "int", 0), (1, 5)),
            ("op", 1, "*", ("const", "int", 3), ("const", "int", 4), (2, 11)),
            ("op", 2, "+", ("const", "int", 2), ("mem", 1), (2, 7)),
            ("copia", 0, ("mem", 2), (2, 1)),
            ("print", ("mem", 0), (3, 1)),
        ]
        bc = gerar_bytecode(ri, ["int", "int", "int"])
        self.assertEqual(bc["versao"], 1)
        self.assertEqual(bc["memoria"], ["int", "int", "int"])
        self.assertEqual(bc["instrucoes"], [
            ["PUSH_INT", 0], ["STORE", 0],
            ["PUSH_INT", 3], ["PUSH_INT", 4], ["MUL", None], ["STORE", 1],
            ["PUSH_INT", 2], ["LOAD", 1], ["ADD", None], ["STORE", 2],
            ["LOAD", 2], ["STORE", 0],
            ["LOAD", 0], ["PRINT", None],
            ["HALT", None],
        ])
        self.assertEqual(len(bc["origem"]), len(bc["instrucoes"]))
        self.assertEqual(bc["origem"][4], [2, 11])

    def test_saltos_resolvidos(self):
        ri = [
            ("rotulo", "L1"),
            ("if_false", ("const", "bool", True), "L2"),
            ("goto", "L1"),
            ("rotulo", "L2"),
        ]
        bc = gerar_bytecode(ri, [])
        self.assertEqual(bc["instrucoes"], [
            ["PUSH_BOOL", True], ["JMP_FALSE", 3], ["JMP", 0], ["HALT", None],
        ])

    def test_programa_vazio_tem_halt(self):
        self.assertEqual(gerar_bytecode([], [])["instrucoes"], [["HALT", None]])


if __name__ == "__main__":
    unittest.main()
