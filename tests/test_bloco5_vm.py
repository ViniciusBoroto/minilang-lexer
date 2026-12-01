import unittest

from minilang.vm import VM, ErroExecucao


def rodar(instrucoes, memoria=()):
    saida = []
    VM({"versao": 1, "memoria": list(memoria), "instrucoes": instrucoes}).executar(saida.append)
    return saida


@unittest.skip("bloco 5 ainda nao feito")
class TestesBloco5VM(unittest.TestCase):

    def test_push_store_load_print(self):
        saida = rodar([["PUSH_INT", 7], ["STORE", 0], ["LOAD", 0], ["PRINT", None],
                       ["PUSH_BOOL", False], ["PRINT", None], ["HALT", None]], ["int"])
        self.assertEqual(saida, ["7", "false"])

    def test_jmp_false_consome_a_condicao_nos_dois_caminhos(self):
        saida = rodar([["PUSH_INT", 1],
                       ["PUSH_BOOL", True], ["JMP_FALSE", 99],
                       ["PUSH_BOOL", False], ["JMP_FALSE", 6],
                       ["PUSH_INT", 2],
                       ["PRINT", None], ["HALT", None]])
        self.assertEqual(saida, ["1"])

    def test_jmp(self):
        self.assertEqual(rodar([["JMP", 2], ["PUSH_INT", 5], ["HALT", None]]), [])

    def test_estado_novo_a_cada_execucao(self):
        vm = VM({"versao": 1, "memoria": ["int"], "instrucoes": [["LOAD", 0], ["HALT", None]]})
        for _ in range(2):
            with self.assertRaises(ErroExecucao):
                vm.executar(lambda s: None)

    def test_erros(self):
        casos = [
            [["FOO", None]],                                   # instrucao invalida
            [["PRINT", None], ["HALT", None]],                 # pilha vazia
            [["LOAD", 0], ["HALT", None]],                     # posicao nao escrita
            [["LOAD", 5], ["HALT", None]],                     # posicao invalida
            [["PUSH_BOOL", True], ["STORE", 0], ["HALT", None]],  # tipo da memoria
            [["PUSH_INT", 1], ["JMP_FALSE", 0]],               # JMP_FALSE sem bool
            [["JMP", 0]],                                      # laco infinito -> limite de passos
        ]
        for instrucoes in casos:
            with self.subTest(instrucoes=instrucoes):
                with self.assertRaises(ErroExecucao):
                    rodar(instrucoes, ["int"])


if __name__ == "__main__":
    unittest.main()
